# Illustrated first-time setup

[English README](../README.md) · [Türkçe rehber](INSTALL.tr.md)

There are two parts: prepare Windows/Office once, then install ARCMOffice's Linux integration. If WinBoat and Office already work, jump to **step 4**. The illustrations below are original explanatory drawings, not screenshots; exact upstream screens can differ between versions.

## 1. Prepare the Linux desktop

The verified environment is **CachyOS, KDE Plasma 6.8.4, Wayland, and SDL FreeRDP 3.33.1**. Use a Wayland session. X11 is not an automatic fallback.

On CachyOS/Arch, open a terminal and install these Linux packages:

```bash
sudo pacman -S --needed git python python-yaml freerdp xdg-utils desktop-file-utils
```

Verify the installed client and Python:

```bash
sdl-freerdp3 /version
python3 --version
python3 -c 'import yaml; print(yaml.__version__)'
```

The SDL FreeRDP version must be **3.33.1 or newer**. Python must be **3.10 or newer**. A package that only provides an old X11 `xfreerdp` is insufficient. Other distributions need equivalent packages and a sufficiently recent SDL client, but have not been verified here.

![Linux, WinBoat and Office preparation](images/01-prepare-en.png)

## 2. Install WinBoat and Windows

1. Read the current [WinBoat prerequisites](https://github.com/winboat-org/winboat#prerequisites). Set up the KVM, Docker Engine and Docker Compose requirements described there. ARCMOffice does not configure these services.
2. Download WinBoat from the [official site](https://www.winboat.app/) or its [official releases](https://github.com/winboat-org/winboat/releases/latest). Avoid repackaged Windows/Office bundles.
3. Open WinBoat and complete its Windows setup wizard. Use a Windows edition that provides the Remote Desktop host functionality required by WinBoat.
4. Wait until Windows has completed its initial setup. Open the Windows desktop through WinBoat and verify that it is usable.
5. Keep the existing VM data and the compose file created by WinBoat. The normal ARCMOffice discovery path is `~/.winboat/docker-compose.yml`.

Do not create a second VM just for ARCMOffice. A working existing Docker-backed WinBoat VM is enough. Podman and arbitrary remote RDP servers are outside this release's scope.

## 3. Install Office inside Windows

Within the Windows guest, use [Microsoft's installation instructions](https://support.microsoft.com/en-us/office/lifecycle/officeinstall/download-install-or-reinstall-microsoft-365-or-office-2024-on-a-pc-or-mac) and your own license/subscription. Open Excel, Word and/or PowerPoint once to complete any initial activation or setup dialogs.

Check these before continuing:

- Excel opens normally inside Windows and lets you edit a new workbook.
- Office is installed on a local Windows drive and is visible in WinBoat's application list.
- The WinBoat guest server is running, so its local `/apps` API can identify applications.
- You are using the existing WinBoat Windows account; the local compose file contains its literal `USERNAME` and `PASSWORD` values. Do not publish that file.

ARCMOffice reads those credentials locally. It neither creates a Windows account nor distributes activation tools.

## 4. Download ARCMOffice

In a Linux terminal:

```bash
git clone --depth 1 https://github.com/banadabi/ARCMOffice.git
cd ARCMOffice
```

Alternatively, use GitHub's **Code → Download ZIP**, extract the folder, and open a terminal inside it. Review `install.sh` and the Python package if desired. The installer must run as your normal user, without sudo.

## 5. Install the integration and trust your local VM

```bash
./install.sh --defaults --setup
```

The options mean:

| Option | Effect |
| --- | --- |
| No options | Install the user-local launcher and Open With entries |
| `--defaults` | Also select Office as the default for the registered document types |
| `--setup` | Discover the existing VM and run interactive certificate setup |

![Installation terminal and setup steps](images/02-install-en.png)

Setup prints a SHA-256 certificate fingerprint from the **local** Windows RDP endpoint. Verify that the VM and local port belong to your WinBoat instance, then answer `y`. That fingerprint is saved locally. Future launches refuse an unexpected certificate change; there is no certificate-ignore fallback.

For unattended first setup, an explicit first-trust option is available after installation:

```bash
~/.local/bin/arcmoffice setup --trust-local-certificate
```

This is a deliberate trust decision, not a way to ignore later changes. Use the interactive prompt when you are unsure. A changed certificate requires [explicit replacement](CONFIGURATION.md#certificate-changes).

If setup says a port is not loopback-bound, follow the [local port requirement](CONFIGURATION.md#local-port-requirement). Host ports are discovered automatically; you do not need the developer's port numbers.

## 6. Run the diagnostic check

```bash
~/.local/bin/arcmoffice doctor
```

Check that the requirements, user systemd manager, existing VM port mappings and certificate pin are present. A missing-pin result before running setup is expected. `doctor` does not start the VM or change its configuration.

For a custom compose file:

```bash
~/.local/bin/arcmoffice setup --compose "$HOME/path/to/docker-compose.yml"
```

If you want the shorter `arcmoffice` command, add `~/.local/bin` to your shell's normal PATH configuration or reopen a session where it is already included. The full path always works.

## 7. Open an example from the Linux file manager

1. In Dolphin, open the cloned `ARCMOffice/examples` folder.
2. Right-click `Budget.csv`.
3. Select **Open With → Microsoft Excel (ARCMOffice)**. With `--defaults`, double-clicking also chooses Excel.
4. Select a cell, change its value, and press **Ctrl+S**.
5. If Excel asks to preserve the CSV format, keep CSV.
6. Close the Excel window and reopen the same file. Confirm the changed value is still there.

![Open With, editing and in-place saving](images/03-open-save-en.png)

Your documents must be inside your Linux home directory. Paths with spaces, Turkish characters, commas and apostrophes are handled through an RDP settings file. Newlines and Windows-invalid filename characters are rejected. A comma in the **home-directory root** itself is currently unsupported by drive redirection.

For Word and PowerPoint, use the corresponding Open With entries on a sample DOCX or PPTX. Those associations are included, but only the Excel CSV workflow has been interactively verified on CachyOS so far. Please report additional results with versions and steps, without uploading private documents.

## If a window is unresponsive

Run this from another Linux terminal:

```bash
~/.local/bin/arcmoffice stop
```

This disconnects the client while leaving Windows and its documents running. Close any blocking Office dialogs through the existing VM before retrying. Do not forcibly shut down Windows to clear a client window if you have unsaved documents.

The normal session has **no three-minute expiry**. The client has a 1 GiB RAM / one-core limit, separate from the VM's resources. For diagnostics and recovery, see [troubleshooting](TROUBLESHOOTING.md).

## Remove or reinstall

```bash
~/.local/bin/arcmoffice uninstall
```

Removal deletes the integration and restores still-owned recorded defaults, while preserving later preference changes and your VM, Office, documents, configuration and certificate pin. Re-running `./install.sh --defaults` updates the integration while retaining the original rollback information.
