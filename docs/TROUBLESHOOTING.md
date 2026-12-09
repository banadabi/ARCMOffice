# Troubleshooting / Sorun giderme

[English](../README.md) · [Türkçe](../README.tr.md)

## Stop a frozen client / Donan istemciyi durdurma

```bash
~/.local/bin/arcmoffice stop
```

If the launcher itself is unavailable:

```bash
systemctl --user stop arcmoffice-session.service
```

This disconnects only ARCMOffice's client. It does not shut down Windows or close unsaved documents. The next document launch starts a new client connection.

Türkçe: Bu işlem Windows'u ve kaydedilmemiş belgeleri kapatmaz. Yalnızca ARCMOffice bağlantısı durur. Sonraki dosya açılışında yeni bağlantı başlatılır.

## Cells do not accept clicks or typing / Hücrelere yazılamıyor

- Look for an Office dialog, including one behind another window. Excel may explicitly say it cannot continue because a dialog is open. Acknowledge the informational dialog, then close or cancel the underlying dialog appropriately.
- Do not confirm a save/discard prompt blindly. If necessary, use the existing WinBoat desktop to inspect the dialog.
- Confirm you are using the ARCMOffice **SDL/Wayland** launcher, not a previously created `xfreerdp3` shortcut. Run `arcmoffice doctor`.
- Excel launches use `/x` to avoid joining an existing Excel process with a blocking dialog. File locks and activation/protected-view dialogs still need normal Office handling.

Türkçe: Excel'in arkasında kalmış bir iletişim kutusu hücreleri kilitleyebilir. Önce uyarıyı okuyup ilgili pencereyi kapatın/iptal edin. Kaydet veya vazgeç sorularını görmeden onaylamayın. Eski X11 kısayolu yerine ARCMOffice'in SDL/Wayland bağlantısını kullandığınızı `doctor` ile doğrulayın.

## Transparent, misplaced or unresponsive windows

The initial development attempt with the X11 client produced transparent/unresponsive Office windows on KDE Wayland. The verified workflow used the native SDL client with enhanced RemoteApp and AVC444 instead. Check:

```bash
sdl-freerdp3 /version
~/.local/bin/arcmoffice doctor
```

Use 3.33.1 or newer with SDL RemoteApp support. Avoid replacing the launcher with a collection of unrelated graphics flags. Upstream FreeRDP and window-manager regressions remain possible; report versions, desktop session and reproduction steps.

Türkçe: İlk X11 denemesinde şeffaf/tepkisiz pencereler oluştu. Doğrulanan yol yerel SDL istemcisidir. Sürüm, Wayland oturumu ve bağımlılıkları kontrol edin. Sorun sürüyorsa özel dosya paylaşmadan sürümleri ve tekrar adımlarını bildirin.

## Missing commands / Komut bulunamıyor

- `arcmoffice`: use `~/.local/bin/arcmoffice`; make sure your shell includes `~/.local/bin`.
- `sdl-freerdp3`: install a sufficiently recent FreeRDP package with the SDL client; an old X11-only package is insufficient.
- `yaml`: on CachyOS, install `python-yaml` using pacman. Do not use `sudo pip` to modify the distribution's Python.
- `systemd user manager`: start from a regular logged-in desktop session, not sudo or a detached root shell.

Türkçe: Önce tam başlatıcı yolunu deneyin. CachyOS'ta Python bağımlılığını `python-yaml` paketiyle sağlayın. Kurucuyu sudo/root ile çalıştırmayın.

## VM, ports or Office not found

Open WinBoat once, complete Windows initialization and check that Office appears in its application list. This release supports Docker's `services.windows` compose layout, literal credentials and explicitly loopback-bound ports. For a custom location, run:

```bash
~/.local/bin/arcmoffice setup --compose "$HOME/path/to/docker-compose.yml"
```

The RDP startup wait and guest API readiness wait are each bounded at 90 seconds. A cold Windows boot may therefore take longer than a warm launch. See [configuration](CONFIGURATION.md) for the port and compose requirements. Docker errors are summarized rather than dumping compose content that might contain a password.

Türkçe: WinBoat ve Windows'u açıp Office'in uygulama listesinde bulunduğunu kontrol edin. Özel compose yolunu setup ile belirtin. Hatalarda gerçek compose içeriğini paylaşmayın; parola içerebilir.

## Certificate mismatch / Sertifika uyuşmazlığı

Do not remove certificate verification. Check that the intended Windows VM is running. If you intentionally changed that VM's certificate, follow [certificate replacement](CONFIGURATION.md#certificate-changes).

Türkçe: Sertifika denetimini kapatmayın. Doğru sanal makineyi doğruladıktan sonra beklenen değişiklik için açık yenileme komutunu kullanın.

## CSV delimiters, encoding or changed numbers

Excel applies its own CSV interpretation, regional delimiter, number and date conversion rules. Leading zeros may be lost when a value is treated as a number. For controlled imports, use Excel's normal **Data → From Text/CSV** workflow and choose the delimiter, encoding and column types. Keep the requested CSV format when saving. ARCMOffice transports the file path; it does not convert CSV data.

Türkçe: Yanlış ayırıcı/kodlama veya baştaki sıfırların kaybı Excel'in veri yorumlamasından kaynaklanabilir. Gerekirse **Veri → Metin/CSV'den** ile ayırıcıyı, kodlamayı ve sütun türünü seçin. Kaydederken CSV biçimini koruyun. ARCMOffice CSV içeriğini dönüştürmez.

## Diagnostics and reporting / Tanılama ve bildirim

```bash
~/.local/bin/arcmoffice doctor --json
journalctl --user-unit=arcmoffice-session.service -n 60 --no-pager
systemctl --user show arcmoffice-session.service -p ActiveState -p MemoryCurrent -p MemoryMax
```

The connection log defaults to `~/.local/state/arcmoffice/connection.log`. Review logs before sharing: file names, usernames or other metadata can be private. Never post passwords, tokens, compose files or real business documents. Include whether the result is a desktop/Office workflow test or only an automated unit test.

Türkçe: Logları paylaşmadan önce inceleyip özel dosya adlarını ve kişisel bilgileri çıkarın. Parola, token, gerçek compose dosyası veya iş belgesi paylaşmayın. Testin masaüstünde gerçek Office ile mi yoksa yalnızca otomatik test olarak mı yapıldığını belirtin.
