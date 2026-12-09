import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import patch
import os

from arcmoffice import core
try:
    from arcmoffice import cli
except ImportError:
    cli = None


class CLIRequirements(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(cli, 'The installed CLI must provide setup, doctor and open commands')

    def test_version_does_not_require_windows_or_a_certificate(self):
        result = subprocess.run([sys.executable, '-m', 'arcmoffice', '--version'],
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('0.1.0', result.stdout)

    def test_unknown_extensions_need_an_explicit_office_application(self):
        with self.assertRaises(core.UserError):
            cli.choose_application('auto', ['example.unknown'])
        self.assertEqual(cli.choose_application('auto', ['Örnek.XLSX']), 'excel')
        self.assertEqual(cli.choose_application('auto', ['report.docx']), 'word')
        self.assertEqual(cli.choose_application('auto', ['slides.pptx']), 'powerpoint')
        self.assertEqual(cli.choose_application('word', ['example.unknown']), 'word')

    def test_service_command_limits_only_the_client_and_has_no_credentials(self):
        with tempfile.TemporaryDirectory() as directory:
            paths = core.Paths.create(Path(directory), {})
            args = cli.service_command(paths, 'excel', ['/example.csv'])
        self.assertIn('--property=MemoryMax=1G', args)
        self.assertIn('--property=CPUQuota=100%', args)
        self.assertFalse(any('RuntimeMaxSec' in arg for arg in args))
        self.assertFalse(any(arg.startswith('/p:') for arg in args))
        self.assertEqual(args[-1], '/example.csv')

    def test_config_invalid_types_are_actionable_errors(self):
        with tempfile.TemporaryDirectory() as directory:
            paths = core.Paths.create(Path(directory), {})
            core.private_write(paths.config, json.dumps({'compose': 123}))
            with self.assertRaises(core.UserError):
                core.WinBoat(paths)

    def test_systemd_cannot_expand_literal_dollar_signs_in_document_names(self):
        with tempfile.TemporaryDirectory() as directory:
            paths = core.Paths.create(Path(directory), {})
            literal = str(Path(directory) / 'report${USER}-$HOME.csv')
            args = cli.service_command(paths, 'excel', [literal])
        self.assertIn('--expand-environment=no', args)
        self.assertEqual(args[-1], literal)

    def test_relative_input_is_absolutized_before_the_user_service_changes_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            paths = core.Paths.create(home, {})
            work = home / 'work'
            work.mkdir()
            (home / 'report.csv').write_text('wrong file')
            wanted = work / 'report.csv'
            wanted.write_text('right file')
            pin = home / 'pin'
            pin.touch()
            vm = SimpleNamespace(pin_path=pin, credentials=lambda: ('Example', 'user', 'not-real'))
            previous = Path.cwd()
            try:
                os.chdir(work)
                with patch.object(cli, 'require_dependencies'), patch.object(cli, 'WinBoat', return_value=vm):
                    with patch.object(cli.subprocess, 'run'), patch.object(cli, 'run_command') as run:
                        cli.open_files(paths, SimpleNamespace(app='auto', files=['report.csv'], session=False))
                self.assertEqual(run.call_args.args[0][-1], str(wanted))
            finally:
                os.chdir(previous)


if __name__ == '__main__':
    unittest.main()
