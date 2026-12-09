<p align="center"><img src="docs/images/banner.png" alt="ARCMOffice — gerçek Microsoft Office ile Linux dosyalarını açın; CachyOS üzerinde test edildi" width="100%"></p>

# ARCMOffice

[English](README.md) · [Türkçe](README.tr.md) · [Resimli kurulum](docs/INSTALL.tr.md) · [Illustrated setup](docs/INSTALL.en.md)

**Linux dosyalarını mevcut WinBoat sanal makinenizdeki gerçek Microsoft Excel, Word ve PowerPoint ile açın.** Sağ tık → **Birlikte Aç → Microsoft Excel (ARCMOffice)** seçin, düzenleyin ve aynı Linux dosyasına kaydedin.

**CachyOS üzerinde test edildi ve çalıştı.** **9 Aralık 2026** tarihinde **CachyOS + KDE Plasma 6.8.4 / Wayland + SDL FreeRDP 3.33.1** ortamında CSV dosyasını Microsoft Excel ile açma, hücre seçme, veri değiştirme, aynı Linux dosyasına kaydetme ve pencereyi kapatma işlemleri kullanıcı tarafından doğrulandı. Paylaşılan pakette ayrıca güvenlik ve geçici bir HOME içinde kurulum/kaldırma testleri bulunur.

ARCMOffice masaüstü entegrasyonunu sağlar. **Windows ve Office önceden WinBoat içinde kurulmuş olmalıdır.** Proje Windows veya Office içermez; bunları indirmez, etkinleştirmez ve lisans sağlamaz. İlk kez kuruyorsanız hızlı komuttan önce [ayrıntılı resimli rehberi](docs/INSTALL.tr.md) izleyin.

## Hızlı kurulum

Docker kullanan WinBoat ortamınız çalışıyorsa, Windows içinde Office kuruluysa ve [gereksinimler](#gereksinimler) hazırsa:

```bash
git clone --depth 1 https://github.com/banadabi/ARCMOffice.git && cd ARCMOffice && ./install.sh --defaults --setup
```

Komutu normal masaüstü kullanıcınızla, **sudo kullanmadan** çalıştırın. Kurulum yerel sanal makinenin sertifika parmak izini gösterip onay ister. Bunun kendi WinBoat ortamınız olduğundan emin olduktan sonra onaylayın.

![Temsili hızlı kurulum görseli](docs/images/02-install-tr.png)

Kurucu entegrasyonu kullanıcı hesabınıza kopyalar, üç **Birlikte Aç** seçeneği ekler ve `--defaults` ile desteklenen Office dosyalarının varsayılan uygulamasını değiştirir. Docker, güvenlik duvarı, Windows veya Office ayarlarını değiştirmez.

Yalnızca sağ tık seçenekleri eklensin, varsayılan uygulamalar değişmesin isterseniz:

```bash
./install.sh
~/.local/bin/arcmoffice setup
```

## Açma, düzenleme ve kaydetme

1. Dolphin veya XDG uyumlu dosya yöneticinizde dosyaya sağ tıklayın.
2. **Birlikte Aç → Microsoft Excel / Word / PowerPoint (ARCMOffice)** seçin.
3. Windows Office uygulamasında düzenleyip **Ctrl+S** ile kaydedin.
4. İşiniz bitince uygulama penceresini kapatın. Normal belge işlerinde Windows masaüstüne girmeniz gerekmez.

![Temsili sağ tık ve aynı dosyaya kaydetme görseli](docs/images/03-open-save-tr.png)

Linux ev klasörünüz bağlantı sırasında `\\tsclient\Linux` olarak paylaşılır. Dosya kendi konumunda açılır; başka bir çalışma kopyasına veya buluta aktarılmaz. Excel biçim sorarsa CSV dosyası için CSV biçimini koruyun. Excel'in ayırıcı, karakter kodlaması ve otomatik tarih/sayı dönüşümü davranışları geçerlidir; önemli bir dosyada çalışmadan önce örnek dosyayla deneyin.

Denemek için [örnek CSV dosyasını](examples/Budget.csv) kullanabilirsiniz.

## Gereksinimler

| Gereksinim | Açıklama |
| --- | --- |
| Masaüstü | Systemd kullanıcı yöneticisi ve `systemd-run --expand-environment=no` desteği olan Wayland oturumu; doğrulanan ortam CachyOS/KDE'dir |
| Mevcut sanal makine | **Docker** kullanan [WinBoat](https://www.winboat.app/), Windows konuk servisi çalışır durumda |
| Office | Windows içinde kurulu/lisanslı masaüstü Office; RDP sunuculuğunu destekleyen Windows sürümü |
| RDP istemcisi | SDL RemoteApp desteği olan **`sdl-freerdp3` 3.33.1 veya üzeri** |
| Python | Python 3.10+ ve PyYAML 6.x |
| Masaüstü araçları | `xdg-mime`; `update-desktop-database` önerilir, hata pencereleri için `kdialog` isteğe bağlıdır |

CachyOS/Arch üzerinde Linux tarafındaki bağımlılıklar:

```bash
sudo pacman -S --needed git python python-yaml freerdp xdg-utils desktop-file-utils
```

Ardından `sdl-freerdp3 /version` çıktısını kontrol edin. [Arch paketi](https://archlinux.org/packages/extra/x86_64/freerdp/) ve [WinBoat ön koşulları](https://github.com/winboat-org/winboat#prerequisites) bağlantılarında güncel bilgiler vardır. ARCMOffice kurucusu sizin yerinize paket yöneticisi komutları çalıştırmaz.

## Dosya türleri ve doğrulanan kapsam

| Uygulama | Kaydedilen yaygın türler | Doğrulama |
| --- | --- | --- |
| Microsoft Excel | CSV, XLS, XLSX, XLSM, XLSB, Excel şablonları | **CSV açma, düzenleme, aynı dosyaya kaydetme ve kapatma CachyOS'ta doğrulandı** |
| Microsoft Word | DOC, DOCX, DOCM, Word şablonları, RTF | Programın bulunması ve masaüstü kaydı doğrulandı; belge üzerinde etkileşimli çalışma ayrıca doğrulanmadı |
| Microsoft PowerPoint | PPT, PPTX, PPTM, PPSX, PowerPoint şablonları | Programın bulunması ve masaüstü kaydı doğrulandı; sunum üzerinde etkileşimli çalışma ayrıca doğrulanmadı |

Diğer dağıtımlar, X11 masaüstleri, Podman, uzaktaki Windows sunucuları, macOS ve Windows istemcileri **bu sürümde doğrulanmış hedefler değildir**. Geliştirme sırasında şeffaf/tepkisiz pencereler oluştuğu için X11 istemcisine otomatik geçiş yapılmaz. Yeni bir FreeRDP sürümü her masaüstü ve uygulamada sorunsuzluk garantisi vermez.

## Yararlı komutlar

```bash
arcmoffice doctor
arcmoffice doctor --json
arcmoffice open --app excel "$HOME/Belgeler/Budget.csv"
arcmoffice open --app word "$HOME/Belgeler/Mektup.docx"
arcmoffice open --app powerpoint "$HOME/Belgeler/Sunum.pptx"
arcmoffice stop
arcmoffice uninstall
```

`~/.local/bin` PATH içinde değilse `arcmoffice` yerine `~/.local/bin/arcmoffice` kullanın. Özel compose yolu ve sertifika yenileme için [yapılandırma](docs/CONFIGURATION.md), iletişim kutuları ve bağlantı sorunları için [sorun giderme](docs/TROUBLESHOOTING.md) bölümüne bakın.

## Kaldırma ve güncelleme

```bash
~/.local/bin/arcmoffice uninstall
```

Kaldırıcı yalnızca hâlâ ARCMOffice'i gösteren dosya tercihlerine eski uygulamayı geri yazar. Kurulumdan sonra farklı bir uygulama seçtiyseniz tercihinizi korur. Windows sanal makinesi, Office, belgeler, yerel yapılandırma ve sertifika kaydı tutulur.

Güncellemek için repoda değişiklikleri çekip kurucuyu tekrar çalıştırın. İlk kurulumdaki geri alma bilgileri korunur:

```bash
git pull --ff-only
./install.sh --defaults
```

## Nasıl çalışır?

```mermaid
flowchart LR
    F[Linux dosyası] --> D[Birlikte Aç / masaüstü girdisi]
    D --> A[ARCMOffice]
    A --> S[Kaynak sınırı olan systemd kullanıcı servisi]
    S --> R[SDL FreeRDP / yerel Wayland]
    R --> W[Mevcut WinBoat Windows + Office]
    W -->|Ctrl+S ile aynı dosyaya| F
```

İstemci yerel Wayland, AVC444 görüntü aktarımı, gelişmiş RemoteApp, Excel `/x` seçeneği ve sertifika sabitleme kullanır. Tek bir geçici kullanıcı servisi istemciyi **1 GiB RAM ve bir işlemci çekirdeği** ile sınırlar; Windows sanal makinesinin kaynakları değişmez. Başka bir dosya açılırken istemci bağlantısı yenilenir, Windows uygulamaları çalışmayı sürdürür. Kapalı sanal makinenin ilk açılışı zaman alabilir.

Parola mevcut WinBoat compose dosyasından okunup süreç argümanlarına eklenmeden **stdin** üzerinden aktarılır. Bu repoda gerçek parola, sertifika, iş belgesi veya özel ekran görüntüsü bulunmaz. Ayrıntılar: [güvenlik notları](SECURITY.md).

## Geliştirme ve teşekkür

```bash
python3 -m pip install -r requirements.txt  # geliştirmede sanal ortam kullanın
python3 -m unittest discover -s tests -v
python3 scripts/check_docs.py
bash -n install.sh
```

[Katkı rehberi](CONTRIBUTING.md), [değişiklik kaydı](CHANGELOG.md) ve [görsel kaynakları](docs/images/README.md) bulunur. Kurulum resimleri özgün **temsili çizimlerdir**; gerçek ekran görüntüsü veya ek platform testi kanıtı değildir.

[WinBoat](https://github.com/winboat-org/winboat), [FreeRDP](https://github.com/FreeRDP/FreeRDP), Docker ve XDG araçları sayesinde çalışır. ARCMOffice bağımsız bir topluluk projesidir; Microsoft, WinBoat, CachyOS veya FreeRDP'nin resmî ürünü değildir. Microsoft ürün adları sahiplerinin ticari markalarıdır. Özgün kod ve çizimler [MIT lisanslıdır](LICENSE); Windows, Office veya üçüncü taraf program dosyaları dağıtılmaz.
