<p align="center"><img src="docs/images/banner.png" alt="ARCMOffice — your files, real Microsoft Office; tested on CachyOS" width="100%"></p>

# ARCMOffice

[English](README.md) · [Türkçe](README.tr.md) · [Illustrated setup](docs/INSTALL.en.md) · [Resimli kurulum](docs/INSTALL.tr.md)

**Open Linux documents in real Microsoft Excel, Word and PowerPoint using your existing WinBoat Windows VM.** Right-click → **Open With → Microsoft Excel (ARCMOffice)**, edit, and save back to the original Linux file.

**Tested and working on CachyOS.** On **9 December 2026**, the local workflow was verified on **CachyOS + KDE Plasma 6.8.4 / Wayland + SDL FreeRDP 3.33.1**: opening a CSV in Microsoft Excel, selecting cells, editing, saving to the same Linux file, and closing the window. The user confirmed the complete CSV workflow. The redistributable package also has automated safety and isolated installer tests.

ARCMOffice adds desktop integration. **Windows and Office must already be installed in WinBoat.** They are not included, downloaded, activated or licensed by this project. First-time users: follow the [complete illustrated guide](docs/INSTALL.en.md) before the quick install.

## Quick install

With a working Docker-backed WinBoat VM, Office installed inside Windows, and the [requirements](#requirements) available:

```bash
git clone --depth 1 https://github.com/banadabi/ARCMOffice.git && cd ARCMOffice && ./install.sh --defaults --setup
```

Run this as your normal desktop user, **without sudo**. Setup displays the certificate fingerprint of your local VM and asks you to trust it. Confirm only after checking that this is your own WinBoat instance.

![Illustrated quick installation](docs/images/02-install-en.png)

The installer copies the integration into your user account, registers three **Open With** entries, and—with `--defaults`—makes them the default for supported Office documents. It does not change Docker, firewall, Windows or Office settings.

For menu entries without changing defaults:

```bash
./install.sh
~/.local/bin/arcmoffice setup
```

## Open, edit, save

1. Right-click a document in Dolphin or another XDG-compatible file manager.
2. Choose **Open With → Microsoft Excel / Word / PowerPoint (ARCMOffice)**.
3. Edit it in the Windows Office application and press **Ctrl+S**.
4. Close the application window when finished. You do not need to enter the Windows desktop for normal document work.

![Illustrated Open With and in-place saving](docs/images/03-open-save-en.png)

Documents under your Linux home directory are exposed as `\\tsclient\Linux` during the RDP connection. Files are opened in place; no working copy is uploaded or substituted. If Excel asks which format to retain, keep CSV when editing a CSV. Excel's normal delimiter, encoding and automatic date/number conversion rules still apply; try an example file before editing important data.

You can try the included [example CSV](examples/Budget.csv).

## Requirements

| Requirement | Details |
| --- | --- |
| Desktop | A Wayland desktop with a working systemd user manager and `systemd-run --expand-environment=no` support; CachyOS/KDE is the verified environment |
| Existing VM | [WinBoat](https://www.winboat.app/) using **Docker**, with its Windows guest server running |
| Office | Your installed/licensed Windows desktop Office applications; an RDP-capable Windows edition |
| RDP client | **`sdl-freerdp3` 3.33.1 or newer**, with SDL RemoteApp support |
| Python | Python 3.10+ and PyYAML 6.x |
| Desktop tools | `xdg-mime`; `update-desktop-database` is recommended; `kdialog` is optional for error dialogs |

On CachyOS/Arch, Linux-side prerequisites can be installed with:

```bash
sudo pacman -S --needed git python python-yaml freerdp xdg-utils desktop-file-utils
```

Then verify `sdl-freerdp3 /version`. See the [Arch package](https://archlinux.org/packages/extra/x86_64/freerdp/) and [WinBoat prerequisites](https://github.com/winboat-org/winboat#prerequisites). ARCMOffice's installer does not run package-manager commands for you.

## Supported files and verified scope

| Application | Registered common types | Verification |
| --- | --- | --- |
| Microsoft Excel | CSV, XLS, XLSX, XLSM, XLSB, Excel templates | **CSV opening, editing, original-file saving and closing verified on CachyOS** |
| Microsoft Word | DOC, DOCX, DOCM, Word templates, RTF | Executable discovery and desktop registration verified; interactive document workflow not yet independently verified |
| Microsoft PowerPoint | PPT, PPTX, PPTM, PPSX, PowerPoint templates | Executable discovery and desktop registration verified; interactive presentation workflow not yet independently verified |

Other distributions, X11 desktops, Podman, remote Windows hosts, macOS and Windows clients are **not verified targets of this release**. There is no silent fallback to the X11 client: that path produced transparent/unresponsive windows during development. A newer FreeRDP release alone is not a guarantee for every application or desktop.

## Useful commands

```bash
arcmoffice doctor
arcmoffice doctor --json
arcmoffice open --app excel "$HOME/Documents/Budget.csv"
arcmoffice open --app word "$HOME/Documents/Letter.docx"
arcmoffice open --app powerpoint "$HOME/Documents/Slides.pptx"
arcmoffice stop
arcmoffice uninstall
```

If `~/.local/bin` is not on your `PATH`, use `~/.local/bin/arcmoffice` instead. [Configuration](docs/CONFIGURATION.md) covers a custom compose path and certificate replacement. [Troubleshooting / Sorun giderme](docs/TROUBLESHOOTING.md) covers hidden dialogs, client freezes, ports and missing dependencies.

## Removal and updates

```bash
~/.local/bin/arcmoffice uninstall
```

Removal restores recorded defaults only when they still point to ARCMOffice; it preserves an application you selected after installing. The Windows VM, Office, documents and local configuration/certificate pin remain intact.

To update, pull the repository and run the installer again. The original rollback information is retained:

```bash
git pull --ff-only
./install.sh --defaults
```

## How it works

```mermaid
flowchart LR
    F[Linux document] --> D[Open With / desktop entry]
    D --> A[ARCMOffice]
    A --> S[Resource-limited systemd user session]
    S --> R[SDL FreeRDP / native Wayland]
    R --> W[Existing WinBoat Windows + Office]
    W -->|Ctrl+S through the redirected home share| F
```

The client uses native Wayland, AVC444 graphics, enhanced RemoteApp, Excel's `/x` switch and certificate pinning. A single transient user service limits the client to **1 GiB RAM and one CPU core**; these limits do not resize the Windows VM. Opening another document replaces the client connection while Windows applications remain running. The first launch of a stopped VM can take time.

Credentials are read from your existing local WinBoat compose file and passed through **stdin**, not process arguments. No real credentials, certificates, business documents or private screenshots are included here. See [security notes](SECURITY.md).

## Development and credits

```bash
python3 -m pip install -r requirements.txt  # use a virtual environment for development
python3 -m unittest discover -s tests -v
python3 scripts/check_docs.py
bash -n install.sh
```

See [contributing](CONTRIBUTING.md), [changelog](CHANGELOG.md) and [visual sources](docs/images/README.md). All installation pictures are original **illustrations**, not screenshots or evidence of additional platform testing.

Built on [WinBoat](https://github.com/winboat-org/winboat), [FreeRDP](https://github.com/FreeRDP/FreeRDP), Docker and the XDG desktop ecosystem. ARCMOffice is an independent community project and is not affiliated with Microsoft, WinBoat, CachyOS or FreeRDP. Microsoft product names are their owners' trademarks. Original ARCMOffice code and illustrations are [MIT licensed](LICENSE); no Windows, Office or upstream binaries are redistributed.
