# Contributing

Please include the distribution, desktop, Wayland/X11 session type, `sdl-freerdp3 /version`, application and reproducible steps when reporting a compatibility result. Use a small, invented sample document. Never attach your real compose file, passwords or business data.

## Development setup

```bash
git clone https://github.com/banadabi/ARCMOffice.git
cd ARCMOffice
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python scripts/check_docs.py
bash -n install.sh
```

The installer tests need Linux `xdg-utils` and `desktop-file-utils`. They set a temporary HOME and XDG directories; they do not edit the live desktop's file preferences or require Windows. Tests that construct a service command do not start a real service.

Run an installed-package smoke test in a separate temporary HOME before changing the installer. Do not run setup against an unrelated Windows host. For real UI verification, use a disposable sample inside your home and record open, cell/text selection, editing, save-back, reopening and close separately. Automated tests are not a substitute for a new application's desktop workflow check.

## Code layout

- `arcmoffice/core.py`: local paths, file mapping, certificate and existing VM discovery.
- `arcmoffice/cli.py`: setup/doctor, native Wayland sessions and service lifecycle.
- `arcmoffice/installer.py`: user-local installation, desktop entries and selective default rollback.
- `scripts/render_visuals.py`: original documentation artwork (optional Pillow dependency).
- `tests/`: behavior and safety tests using Python's unittest.

Keep credentials out of argv, stdout and the repository. Keep the certificate-pin refusal behavior. Prefer a failing regression test before changing file mapping, certificate handling or association rollback. Describe the actual tested scope rather than claiming universal Office/Linux compatibility.

Commit messages use Conventional Commits. Open a pull request from a feature branch. CI must pass before merging. See [security notes](SECURITY.md) before posting diagnostics.

Türkçe katkılar ve test sonuçları da kabul edilir. Ortam sürümlerini ve tekrar adımlarını yazın; gerçek iş dosyası veya parolalı yapılandırma paylaşmayın. README ve kurulum rehberlerindeki İngilizce/Türkçe davranış açıklamalarını birlikte güncelleyin.
