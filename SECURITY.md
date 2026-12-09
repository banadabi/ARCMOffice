# Security notes / Güvenlik notları

ARCMOffice runs as the desktop user and communicates with that user's existing local Docker/WinBoat environment. It does not install privileged services, create Windows users, modify firewall rules, provide activation tools or disable Office's macro/protected-view controls.

- Only explicitly loopback-bound RDP and guest API ports are accepted.
- Initial certificate trust is explicit. Unexpected certificate changes are refused until explicitly replaced through setup.
- The existing WinBoat compose file supplies credentials; ARCMOffice does not copy those credentials into its configuration or process arguments.
- A private RDP settings file contains the application and document paths. The password travels through the child process's stdin. Local state/log files are private to the user; log metadata still needs review before sharing.
- The Linux home directory is redirected into the Windows session. Windows/Office can access that share. Use only a Windows VM you trust, just as you would when using WinBoat's own home sharing.
- ARCMOffice does not upload documents. Windows, Office, Docker and WinBoat remain separate software with their own behavior and settings.

Do not put credentials, access tokens, certificate files, private screenshots or real documents in public issues. Report a suspected vulnerability with a minimal non-sensitive description first. Use GitHub's private vulnerability reporting if it is available; do not publish exploit details containing user data.

Türkçe: Uygulama masaüstü kullanıcısı olarak çalışır. İlk sertifika güveni açıkça verilir; değişiklikler otomatik kabul edilmez. Parola süreç argümanlarına veya proje dosyalarına yazılmaz. Ev klasörü Windows oturumuna yönlendirildiği için yalnızca güvendiğiniz sanal makineyle kullanın. Sorun bildirimlerinde parola, token, gerçek compose dosyası veya iş belgesi paylaşmayın.
