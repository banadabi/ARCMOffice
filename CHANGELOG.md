# Changelog

## [Unreleased]

### Added

- User-local ARCMOffice integration for an existing Docker-backed WinBoat VM.
- Excel, Word and PowerPoint Open With entries and optional default associations.
- Native Wayland SDL FreeRDP sessions, certificate pinning, stdin credentials and client resource limits.
- Setup, doctor, stop and ownership-aware uninstall commands.
- Portable filenames through private RDP settings files; no temporary document copies.
- English and Turkish README files, first-time illustrated guides and original image sources.
- Automated safety, CLI and isolated installer/rollback tests with CI.

### Verified

- CachyOS / KDE Plasma 6.8.4 / Wayland / SDL FreeRDP 3.33.1: Microsoft Excel CSV open, edit, original-file save and close, confirmed by the user on 2026-12-09.
- Word and PowerPoint executable discovery and desktop registration; their interactive workflows are not yet verified.
