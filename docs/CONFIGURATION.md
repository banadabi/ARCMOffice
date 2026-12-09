# Configuration / Yapılandırma

[English](../README.md) · [Türkçe](../README.tr.md)

## Local files

| Location (default) | Purpose |
| --- | --- |
| `~/.local/bin/arcmoffice` | Installed launcher |
| `~/.local/share/arcmoffice/lib/` | Installed Python package |
| `~/.local/share/applications/arcmoffice-*.desktop` | Excel, Word and PowerPoint desktop entries |
| `~/.config/arcmoffice/config.json` | Non-secret VM discovery settings |
| `~/.local/state/arcmoffice/certificate.sha256` | Trusted Windows TLS fingerprint |
| `~/.local/state/arcmoffice/connection.log` | Local client diagnostics |
| `~/.local/share/arcmoffice/install-manifest.json` | Previous default-application IDs for removal |

Standard `XDG_CONFIG_HOME`, `XDG_DATA_HOME` and `XDG_STATE_HOME` are respected. `HOME`, `WAYLAND_DISPLAY`, `XDG_RUNTIME_DIR` and the session D-Bus address come from your desktop session. The child SDL client uses `SDL_VIDEODRIVER=wayland`. ARCMOffice does not read a project `.env` file.

Türkçe: Standart XDG klasörleri desteklenir. Parola bu yapılandırma dosyalarına kopyalanmaz; mevcut WinBoat compose dosyasından okunur. Kaldırma sonrasında yapılandırma ve sertifika kaydı tutulur.

## Custom WinBoat location

```bash
arcmoffice setup --compose "$HOME/VMs/WinBoat/docker-compose.yml" --container WinBoat
```

`--container` is optional; the normal container name is read from the compose file. The supported compose layout is `services.windows`, with literal `USERNAME` and `PASSWORD` values in `environment` (mapping or `KEY=value` list). Compose interpolation, external `env_file` secrets and alternate service layouts are not resolved by this release.

Only these non-secret discovery values are saved:

```json
{
  "compose": "/home/YOUR_USER/.winboat/docker-compose.yml",
  "container": "WinBoat"
}
```

Türkçe: Farklı compose yolunu `--compose`, gerekirse mevcut konteyner adını `--container` ile belirtin. `${VARIABLE}` veya `env_file` üzerinden dolaylı parola okuma bu sürümde desteklenmez. Parolalı gerçek compose dosyasını GitHub'a koymayın.

## Local port requirement

ARCMOffice connects only to **127.0.0.1**, and requires every Docker publication for both `3389/tcp` (RDP) and `7148/tcp` (WinBoat guest API) to use that address. A service published on both loopback and a public address is rejected. Existing **host port numbers are discovered**, not hardcoded.

```bash
docker port WinBoat
```

If these ports are bound to `0.0.0.0`, do not expose them publicly just to make setup pass. In your own WinBoat configuration, preserve the existing host port numbers while binding them to loopback. For example only:

```yaml
ports:
  - "127.0.0.1:47300:3389/tcp"
  - "127.0.0.1:47300:3389/udp"
  - "127.0.0.1:47280:7148/tcp"
```

This restricts those published ports to the local computer. It is a change to your WinBoat configuration, **not a change performed by ARCMOffice**. Back up the compose file and save all Windows documents before applying a container recreation/restart using WinBoat's normal procedure. Do not delete its volumes. To roll back, restore your saved compose file and follow the same restart procedure. Check upstream WinBoat configuration guidance if its UI manages/regenerates this file.

Türkçe: Portların yalnızca yerel makineye açık olması gerekir. Örnekteki portları körlemesine kopyalamayın; kendi host portlarınıza `127.0.0.1` bağlamasını ekleyin. Bu değişikliği ARCMOffice yapmaz. Önce compose yedeğini alın ve Windows belgelerini kaydedin; WinBoat'un normal yeniden başlatma/yeniden oluşturma yöntemini kullanın. Volume silmeyin. Geri almak için yedeği geri koyup aynı başlatma işlemini uygulayın.

## Certificate changes

Launches compare the current certificate with the stored fingerprint, and FreeRDP enforces that pin during authentication. A changed Windows certificate causes a refusal instead of silently disabling verification.

After independently checking that you recreated/reinstalled the intended local VM:

```bash
arcmoffice setup --replace-certificate
```

The command shows the new fingerprint and asks for trust. `--trust-local-certificate` can be added when you intentionally want a noninteractive trust decision. It never makes ordinary launches ignore certificate changes.

Türkçe: Windows'u yeniden kurduysanız veya sertifikası değiştiyse önce bunun beklenen bir değişiklik olduğunu doğrulayın. Ardından `setup --replace-certificate` ile yeni parmak izini inceleyip onaylayın. Normal açılışlarda sertifika kontrolü kapatılmaz.

## Files and resource limits

Documents must resolve to files inside the current user's home directory. A symlink to an outside location is rejected. No document is copied to a temporary working directory. Filename characters that Windows cannot represent are rejected. The home root must not contain a comma.

The transient `arcmoffice-session.service` limits the **Linux client**, not the VM, to 1 GiB RAM and 100% of one CPU core. It has no session-duration expiry. There is one client connection per user; opening another file disconnects the previous client before reconnecting to the same Windows account. Existing Windows apps remain running. Relative input paths are resolved before this transition, and systemd argument expansion is disabled so literal `$` characters remain part of the filename. A document already locked in another Office process can still produce Office's normal file-in-use dialog.

A stopped container is started on demand. RDP certificate readiness and the guest application API each have a bounded 90-second startup wait; Docker's Running status alone does not mean Windows has finished booting. A certificate mismatch is still rejected once the certificate becomes available.

Türkçe: Dosya ev klasörünüzde kalır, geçici kopya oluşturulmaz. Sınırlar yalnızca Linux istemcisine uygulanır. Başka bir dosya açılırken istemci bağlantısı yenilenir; Windows'taki açık uygulamalar kapatılmaz. Başka bir Office süreci dosyayı kilitlemişse normal dosya kullanımda uyarısı çıkabilir.
