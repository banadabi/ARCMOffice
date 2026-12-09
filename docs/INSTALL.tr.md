# İlk kez kuranlar için resimli rehber

[Türkçe README](../README.tr.md) · [English guide](INSTALL.en.md)

Kurulum iki bölümden oluşur: önce Windows/Office ortamını bir kez hazırlamak, ardından ARCMOffice'in Linux entegrasyonunu kurmak. WinBoat ve Office zaten çalışıyorsa **4. adıma** geçin. Aşağıdaki resimler açıklayıcı, özgün temsili çizimlerdir; gerçek ekran görüntüsü değildir. Uygulamaların ekranları sürüme göre değişebilir.

## 1. Linux masaüstünü hazırlayın

Doğrulanan ortam **CachyOS, KDE Plasma 6.8.4, Wayland ve SDL FreeRDP 3.33.1**'dir. Wayland oturumu kullanın. X11'e otomatik geçiş yapılmaz.

CachyOS/Arch üzerinde terminali açıp Linux bağımlılıklarını kurun:

```bash
sudo pacman -S --needed git python python-yaml freerdp xdg-utils desktop-file-utils
```

Ardından kontrol edin:

```bash
sdl-freerdp3 /version
python3 --version
python3 -c 'import yaml; print(yaml.__version__)'
```

SDL FreeRDP **3.33.1 veya üzeri**, Python **3.10 veya üzeri** olmalıdır. Yalnızca eski X11 `xfreerdp` istemcisini sağlayan bir paket yeterli değildir. Diğer dağıtımlarda eşdeğer paketler ve yeterince yeni SDL istemcisi gerekir; bu dağıtımlar burada doğrulanmadı.

![Linux, WinBoat ve Office hazırlığı](images/01-prepare-tr.png)

## 2. WinBoat ve Windows'u kurun

1. Güncel [WinBoat ön koşullarını](https://github.com/winboat-org/winboat#prerequisites) okuyun. Orada açıklanan KVM, Docker Engine ve Docker Compose gereksinimlerini hazırlayın. ARCMOffice bu servisleri yapılandırmaz.
2. WinBoat'u [resmî sitesinden](https://www.winboat.app/) veya [resmî sürümlerinden](https://github.com/winboat-org/winboat/releases/latest) indirin. Yeniden paketlenmiş Windows/Office paketleri kullanmayın.
3. WinBoat'u açıp Windows kurulum sihirbazını tamamlayın. WinBoat'un gerektirdiği Uzak Masaüstü sunuculuğunu destekleyen bir Windows sürümü seçin.
4. Windows'un ilk hazırlığı bitene kadar bekleyin. WinBoat üzerinden Windows masaüstünü açıp kullanılabildiğini kontrol edin.
5. WinBoat'un oluşturduğu sanal makine verilerini ve compose dosyasını koruyun. ARCMOffice'in normal keşif yolu `~/.winboat/docker-compose.yml` dosyasıdır.

ARCMOffice için ikinci bir sanal makine kurmayın. Docker kullanan mevcut, çalışan WinBoat ortamı yeterlidir. Podman ve uzaktaki genel RDP sunucuları bu sürümün kapsamı dışındadır.

## 3. Windows içinde Office'i hazırlayın

Windows konuğunda kendi lisansınız/aboneliğinizle [Microsoft'un kurulum yönergelerini](https://support.microsoft.com/en-us/office/lifecycle/officeinstall/download-install-or-reinstall-microsoft-365-or-office-2024-on-a-pc-or-mac) uygulayın. İlk etkinleştirme ve hazırlık pencerelerini tamamlamak için kullanacağınız Excel, Word veya PowerPoint'i en az bir kez açın.

Devam etmeden önce şunları kontrol edin:

- Excel, Windows içinde normal açılıyor ve yeni çalışma kitabında düzenleme yapılabiliyor.
- Office yerel bir Windows sürücüsünde kurulu ve WinBoat'un uygulama listesinde görünüyor.
- WinBoat konuk servisi çalışıyor; yerel `/apps` API'si programları bulabiliyor.
- Mevcut WinBoat Windows hesabını kullanıyorsunuz; yerel compose dosyasında doğrudan yazılmış `USERNAME` ve `PASSWORD` değerleri var. Bu dosyayı paylaşmayın.

ARCMOffice parolayı yalnızca yerel dosyadan okur. Windows hesabı oluşturmaz ve etkinleştirme aracı dağıtmaz.

## 4. ARCMOffice'i indirin

Linux terminalinde:

```bash
git clone --depth 1 https://github.com/banadabi/ARCMOffice.git
cd ARCMOffice
```

İsterseniz GitHub'dan **Code → Download ZIP** ile indirip klasörü çıkartın ve o klasörde terminal açın. `install.sh` ve Python kaynaklarını inceleyebilirsiniz. Kurucuyu normal kullanıcıyla, sudo kullanmadan çalıştırın.

## 5. Entegrasyonu kurup yerel sanal makineye güven verin

```bash
./install.sh --defaults --setup
```

Seçeneklerin anlamları:

| Seçenek | Etkisi |
| --- | --- |
| Seçeneksiz | Kullanıcıya özel başlatıcı ve Birlikte Aç girdilerini kurar |
| `--defaults` | Kayıtlı Office dosya türlerinin varsayılan uygulamasını da değiştirir |
| `--setup` | Mevcut sanal makineyi bulup etkileşimli sertifika kurulumunu başlatır |

![Kurulum terminali ve ayar adımları](images/02-install-tr.png)

Kurulum **yerel** Windows RDP bağlantısının SHA-256 sertifika parmak izini gösterir. Sanal makinenin ve yerel portun kendi WinBoat ortamınıza ait olduğunu doğruladıktan sonra `y` yazın. Parmak izi yerelde tutulur. Sonraki açılışlarda beklenmeyen sertifika değişikliği reddedilir; sertifika kontrolünü atlayan bir geri dönüş yoktur.

İlk güven kararını açıkça vererek etkileşimsiz kurulum yapmak için:

```bash
~/.local/bin/arcmoffice setup --trust-local-certificate
```

Bu seçenek sonraki sertifika değişikliklerini görmezden gelmez. Emin değilseniz etkileşimli onayı kullanın. Sertifika değiştiğinde [açık yenileme işlemi](CONFIGURATION.md#certificate-changes) gerekir.

Yerel port uyarısı çıkarsa [port gereksinimini](CONFIGURATION.md#local-port-requirement) inceleyin. Port numaraları otomatik keşfedilir; geliştiricinin port numaralarını kullanmanız gerekmez.

## 6. Tanılama kontrolünü çalıştırın

```bash
~/.local/bin/arcmoffice doctor
```

Bağımlılıkların, systemd kullanıcı yöneticisinin, sanal makine portlarının ve sertifika kaydının hazır olduğunu kontrol edin. `setup` öncesinde sertifika kaydının eksik görünmesi normaldir. `doctor` sanal makineyi başlatmaz ve yapılandırmasını değiştirmez.

Farklı bir compose dosyası kullanıyorsanız:

```bash
~/.local/bin/arcmoffice setup --compose "$HOME/özel/yol/docker-compose.yml"
```

Kısa `arcmoffice` komutu bulunamıyorsa `~/.local/bin` yolunu kabuğunuzun normal PATH ayarına ekleyin veya bu yolun zaten eklendiği yeni bir oturum açın. Tam dosya yolu her durumda kullanılabilir.

## 7. Linux dosya yöneticisinden örnek açın

1. Dolphin'de indirdiğiniz `ARCMOffice/examples` klasörünü açın.
2. `Budget.csv` dosyasına sağ tıklayın.
3. **Birlikte Aç → Microsoft Excel (ARCMOffice)** seçin. `--defaults` ile kurduysanız çift tıklama da Excel'i seçer.
4. Bir hücre seçip değerini değiştirin ve **Ctrl+S** ile kaydedin.
5. Excel biçimi korumayı sorarsa CSV olarak bırakın.
6. Excel penceresini kapatıp aynı dosyayı yeniden açın. Değişikliğin kaldığını kontrol edin.

![Birlikte Aç, düzenleme ve aynı dosyaya kaydetme](images/03-open-save-tr.png)

Dosyalar Linux ev klasörünüzün içinde olmalıdır. Boşluk, Türkçe karakter, virgül ve kesme işareti içeren dosya adları RDP ayar dosyası üzerinden aktarılır. Satır sonu ve Windows'un desteklemediği dosya adı karakterleri reddedilir. **Ev klasörünün kök yolunda** virgül bulunması şu anda sürücü yönlendirmesinde desteklenmez.

Word ve PowerPoint için örnek bir DOCX veya PPTX dosyasında ilgili Birlikte Aç seçeneğini deneyin. Bu bağlantılar eklidir; ancak CachyOS üzerinde etkileşimli olarak doğrulanan akış Excel CSV işlemidir. Ek test sonuçlarını sürümler ve adımlarla bildirebilirsiniz; özel belgelerinizi yüklemeyin.

## Pencere tepkisiz kalırsa

Başka bir Linux terminalinde:

```bash
~/.local/bin/arcmoffice stop
```

Bu komut istemci bağlantısını keser; Windows ve içindeki belgeler çalışmayı sürdürür. Yeniden denemeden önce Office'i engelleyen iletişim kutularını mevcut sanal makineden kapatın. Kaydedilmemiş belgeleriniz varken yalnızca istemci penceresini kapatmak için Windows'u zorla kapatmayın.

Normal bağlantıda **üç dakikalık kapanma sınırı yoktur**. İstemciye, sanal makineden ayrı olarak 1 GiB RAM / bir çekirdek sınırı uygulanır. Ayrıntılar: [sorun giderme](TROUBLESHOOTING.md).

## Kaldırma veya yeniden kurma

```bash
~/.local/bin/arcmoffice uninstall
```

Kaldırma entegrasyonu siler ve hâlâ uygulamaya ait olan dosya tercihlerini geri alır. Sonradan değiştirdiğiniz tercihler, Windows, Office, belgeler, yapılandırma ve sertifika kaydı korunur. Güncellemek için `./install.sh --defaults` komutunu tekrar çalıştırabilirsiniz; ilk geri alma bilgileri tutulur.
