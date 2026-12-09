"""Install/rollback behavior in an isolated HOME, never the live desktop."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from arcmoffice import core
try:
    from arcmoffice import installer
except ImportError:
    installer = None

SOURCE = Path(__file__).resolve().parents[1]


class InstallationRequirements(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(installer, 'A reversible user-local installer must exist')
        self.temp = tempfile.TemporaryDirectory(prefix='arcmoffice-Örnek ')
        self.addCleanup(self.temp.cleanup)
        home = Path(self.temp.name)
        env = {'HOME': str(home), 'XDG_CONFIG_HOME': str(home / '.config'),
               'XDG_DATA_HOME': str(home / '.local/share'),
               'XDG_STATE_HOME': str(home / '.local/state'),
               'XDG_CURRENT_DESKTOP': 'X-Generic', 'XDG_SESSION_DESKTOP': 'Generic',
               'XDG_CONFIG_DIRS': str(home / '.config-system')}
        self.environment = patch.dict(os.environ, env)
        self.environment.start()
        self.addCleanup(self.environment.stop)
        self.paths = core.Paths.create(home, env)
        self.paths.applications.mkdir(parents=True)
        for name in ['before.desktop', 'changed.desktop', 'unrelated.desktop']:
            (self.paths.applications / name).write_text(
                '[Desktop Entry]\nType=Application\nName=Example\nExec=/usr/bin/true\nMimeType=text/csv;image/png;\n')
        self.paths.config.parent.parent.mkdir(parents=True)
        self.mimeapps = self.paths.config.parent.parent / 'mimeapps.list'
        self.mimeapps.write_text('[Default Applications]\ntext/csv=before.desktop;\n'
                                 'image/png=unrelated.desktop;\n')

    def query(self, mime='text/csv'):
        return subprocess.check_output(['xdg-mime', 'query', 'default', mime], text=True).strip()

    def test_menu_only_install_leaves_mime_preferences_untouched(self):
        before = self.mimeapps.read_bytes()
        installer.install(self.paths, SOURCE, make_defaults=False)
        self.assertEqual(self.mimeapps.read_bytes(), before)
        self.assertTrue((self.paths.bin / 'arcmoffice').is_file())
        self.assertTrue((self.paths.applications / 'arcmoffice-word.desktop').is_file())
        self.assertTrue((self.paths.data / 'lib/arcmoffice/core.py').is_file())

    def test_default_install_and_uninstall_restore_previous_application(self):
        installer.install(self.paths, SOURCE, make_defaults=True)
        self.assertEqual(self.query(), 'arcmoffice-excel.desktop')
        installer.uninstall(self.paths)
        self.assertEqual(self.query(), 'before.desktop')
        self.assertEqual(self.query('image/png'), 'unrelated.desktop')
        self.assertFalse((self.paths.bin / 'arcmoffice').exists())
        self.assertFalse((self.paths.applications / 'arcmoffice-excel.desktop').exists())

    def test_uninstall_preserves_a_default_changed_after_installation(self):
        installer.install(self.paths, SOURCE, make_defaults=True)
        subprocess.run(['xdg-mime', 'default', 'changed.desktop', 'text/csv'], check=True, capture_output=True)
        installer.uninstall(self.paths)
        self.assertEqual(self.query(), 'changed.desktop')

    def test_reinstall_keeps_the_original_rollback_information(self):
        installer.install(self.paths, SOURCE, make_defaults=True)
        installer.install(self.paths, SOURCE, make_defaults=True)
        installer.uninstall(self.paths)
        self.assertEqual(self.query(), 'before.desktop')

    def test_existing_unmanaged_launcher_is_not_overwritten(self):
        self.paths.bin.mkdir(parents=True)
        launcher = self.paths.bin / 'arcmoffice'
        launcher.write_text('user-owned content')
        with self.assertRaises(core.UserError):
            installer.install(self.paths, SOURCE)
        self.assertEqual(launcher.read_text(), 'user-owned content')

    def test_uninstall_keeps_configuration_and_certificate_pin(self):
        installer.install(self.paths, SOURCE)
        core.private_write(self.paths.config, '{"container":"Example"}\n')
        core.accept_pin(self.paths.state / 'certificate.sha256', 'a' * 64, trust_first=True)
        installer.uninstall(self.paths)
        self.assertTrue(self.paths.config.exists())
        self.assertTrue((self.paths.state / 'certificate.sha256').exists())

    def test_installed_cli_and_desktop_entries_work_from_a_unicode_home_with_spaces(self):
        installer.install(self.paths, SOURCE)
        result = subprocess.run([str(self.paths.bin / 'arcmoffice'), '--version'],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('0.1.0', result.stdout)
        for name in core.APPLICATIONS:
            subprocess.run(['desktop-file-validate', str(self.paths.applications / installer.desktop_id(name))],
                           capture_output=True, check=True)


if __name__ == '__main__':
    unittest.main()
