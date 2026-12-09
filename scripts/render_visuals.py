"""Render original, privacy-safe installation illustrations (requires Pillow)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/images'
OUT.mkdir(parents=True, exist_ok=True)
NAVY, INK, MUTED = '#0c172b', '#162942', '#62748b'
TEAL, BLUE, GOLD, WHITE = '#0e9f8c', '#2563eb', '#f4b942', '#ffffff'
PALE, LINE = '#f1f5fa', '#d9e3ef'


def font(size, bold=False, mono=False):
    name = 'DejaVuSansMono.ttf' if mono else ('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')
    for folder in ['/usr/share/fonts/TTF', '/usr/share/fonts/truetype/dejavu']:
        path = Path(folder) / name
        if path.exists():
            return ImageFont.truetype(str(path), size)
    return ImageFont.truetype(name, size)


def text(draw, xy, value, size=22, fill=INK, bold=False, mono=False):
    draw.text(xy, value, font=font(size, bold, mono), fill=fill)


def box(draw, bounds, fill=WHITE, outline=None, radius=18):
    draw.rounded_rectangle(bounds, radius=radius, fill=fill, outline=outline, width=2)


def chip(draw, xy, value, fill=TEAL):
    x, y = xy
    width = draw.textlength(value, font=font(19, True)) + 32
    box(draw, (x, y, x + width, y + 38), fill, radius=12)
    text(draw, (x + 16, y + 7), value, 19, WHITE, True)
    return width


def page(number, title, subtitle, language):
    image = Image.new('RGB', (1440, 900), PALE)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, 1440, 186), fill=NAVY)
    chip(draw, (48, 30), 'ARCMOffice', BLUE)
    text(draw, (48, 89), f'{number:02d}  {title}', 36, WHITE, True)
    text(draw, (48, 144), subtitle, 20, '#c7d5e8')
    label = 'Illustrated guide • not a screenshot' if language == 'en' else 'Temsili rehber • gerçek ekran görüntüsü değildir'
    text(draw, (48, 856), label, 18, MUTED)
    text(draw, (1130, 856), 'CachyOS / Wayland', 18, MUTED)
    return image, draw


def prerequisites(language):
    tr = language == 'tr'
    image, d = page(1, 'Önce Windows + Office' if tr else 'Prepare Windows + Office',
                    'Mevcut WinBoat ortamını kullanır.' if tr else 'Use your existing WinBoat environment.', language)
    cards = [
        ('Linux', ['CachyOS / KDE Wayland', 'Python + PyYAML', 'SDL FreeRDP 3.33.1+']),
        ('WinBoat', ['Docker + KVM', 'Windows çalışıyor' if tr else 'Windows is running',
                     'Yerel bağlantı' if tr else 'Local connection']),
        ('Microsoft Office', ['Windows içinde kurulu' if tr else 'Installed inside Windows',
                              'Lisans / abonelik' if tr else 'Your license / subscription',
                              'Excel • Word • PowerPoint']),
    ]
    for index, (heading, lines) in enumerate(cards):
        x = 48 + index * 460
        box(d, (x, 250, x + 424, 670), WHITE, LINE)
        d.ellipse((x + 28, 278, x + 90, 340), fill=[TEAL, BLUE, '#ca4e2a'][index])
        text(d, (x + 49, 289), str(index + 1), 30, WHITE, True)
        text(d, (x + 28, 372), heading, 29, INK, True)
        for line_index, value in enumerate(lines):
            text(d, (x + 28, 444 + 62 * line_index), value, 22, MUTED)
    box(d, (48, 720, 1392, 815), '#e0f3ed')
    text(d, (76, 740), 'ARCMOffice → Linux dosya menüsüne bağlar.' if tr else
         'ARCMOffice → adds the Linux file-manager integration.', 26, TEAL, True)
    text(d, (76, 779), 'Windows veya Office kurmaz.' if tr else 'It does not install Windows or Office.', 20, INK)
    image.save(OUT / f'01-prepare-{language}.png', optimize=True)


def installation(language):
    tr = language == 'tr'
    image, d = page(2, 'Tek komutla entegrasyon' if tr else 'One command to integrate',
                    'Windows ve Office hazır olduğunda.' if tr else 'Once Windows and Office are ready.', language)
    box(d, (48, 236, 1392, 620), NAVY)
    for i, color in enumerate(['#ef7777', GOLD, '#70d4a6']):
        d.ellipse((76 + i * 25, 261, 90 + i * 25, 275), fill=color)
    commands = [
        '$ git clone --depth 1 https://github.com/banadabi/ARCMOffice.git',
        '$ cd ARCMOffice',
        '$ ./install.sh --defaults --setup',
        '',
        'Trust this certificate from your local WinBoat VM? [y/N] y',
        'Setup complete. Detected: Microsoft Excel, Microsoft Word, ...',
    ]
    for i, value in enumerate(commands):
        text(d, (76, 318 + i * 44), value, 23, '#edf3fc' if i < 3 else '#80ddbd', mono=True)
    labels = [('01', 'Yalnızca kullanıcıya kurulur' if tr else 'User-local installation'),
              ('02', 'Sertifikayı doğrula ve onayla' if tr else 'Verify and trust the certificate'),
              ('03', 'Sağ tık seçenekleri hazır' if tr else 'Open With entries are ready')]
    for i, (number, label) in enumerate(labels):
        y = 660 + i * 53
        chip(d, (64, y), number, BLUE)
        text(d, (137, y + 5), label, 24, INK, True)
    image.save(OUT / f'02-install-{language}.png', optimize=True)


def open_save(language):
    tr = language == 'tr'
    image, d = page(3, 'Aç • düzenle • kaydet' if tr else 'Open • edit • save',
                    'Aynı dosya, gerçek Microsoft Office.' if tr else 'The same file, real Microsoft Office.', language)
    box(d, (48, 236, 590, 689), WHITE, LINE)
    text(d, (74, 264), 'Belgeler' if tr else 'Documents', 26, INK, True)
    box(d, (72, 329, 565, 390), '#e1ebff')
    text(d, (96, 345), 'Budget.csv', 25, BLUE, True)
    box(d, (157, 406, 666, 576), WHITE, LINE)
    text(d, (181, 426), 'Birlikte Aç' if tr else 'Open With', 22, MUTED)
    box(d, (170, 471, 653, 537), '#dcf4ea')
    text(d, (190, 490), 'Microsoft Excel (ARCMOffice)', 23, TEAL, True)
    d.line((682, 484, 730, 484), fill=TEAL, width=6)
    d.polygon([(730, 484), (714, 473), (714, 495)], fill=TEAL)
    box(d, (755, 236, 1392, 689), WHITE, LINE)
    box(d, (755, 236, 1392, 296), TEAL)
    text(d, (778, 251), 'Budget.csv — Microsoft Excel', 24, WHITE, True)
    text(d, (780, 319), 'A', 19, MUTED)
    text(d, (1044, 319), 'B', 19, MUTED)
    for row, values in enumerate([('Item', 'Amount'), ('Notebook', '25'), ('Coffee', '12')]):
        y = 354 + row * 65
        for col, value in enumerate(values):
            x = 779 + col * 264
            d.rectangle((x, y, x + 264, y + 65), outline=LINE, width=2)
            text(d, (x + 16, y + 18), value, 23, INK, row == 0)
    d.rectangle((1043, 419, 1307, 484), outline=TEAL, width=4)
    chip(d, (779, 599), 'Ctrl + S', TEAL)
    text(d, (957, 606), 'Kaydet' if tr else 'Save', 25, INK, True)
    box(d, (48, 731, 1392, 814), '#e0f3ed')
    text(d, (76, 754), 'Belgeler/Budget.csv → aynı dosyaya kaydedilir' if tr else
         'Documents/Budget.csv → saved back to the original file', 26, TEAL, True)
    image.save(OUT / f'03-open-save-{language}.png', optimize=True)


def banner():
    image = Image.new('RGB', (1600, 560), NAVY)
    d = ImageDraw.Draw(image)
    for x in range(1000, 1600, 40):
        d.line((x, 0, x - 220, 560), fill='#14243b', width=1)
    chip(d, (72, 55), 'ARCMOffice', BLUE)
    text(d, (72, 144), 'Your files.', 72, WHITE, True)
    text(d, (72, 231), 'Real Microsoft Office.', 57, '#64dbc2', True)
    text(d, (76, 329), 'Open, edit and save from your Linux file manager.', 26, '#c7d5e8')
    chip(d, (76, 426), 'Tested on CachyOS', TEAL)
    text(d, (76, 492), 'Existing WinBoat VM • Native Wayland • In-place files', 21, '#b4c6de')
    for i, (letter, label, color) in enumerate([('W', 'Word', BLUE), ('X', 'Excel', TEAL), ('P', 'PowerPoint', '#ca4e2a')]):
        x = 1018 + i * 172
        y = 154 + (30 if i != 1 else 0)
        box(d, (x, y, x + 150, y + 192), '#1b304a', '#2a4565', 24)
        d.rounded_rectangle((x + 26, y + 26, x + 124, y + 112), radius=16, fill=color)
        text(d, (x + 50, y + 41), letter, 48, WHITE, True)
        text(d, (x + 17, y + 140), label, 18, WHITE, True)
    image.save(OUT / 'banner.png', optimize=True)


if __name__ == '__main__':
    banner()
    for language in ['en', 'tr']:
        prerequisites(language)
        installation(language)
        open_save(language)
    print('Rendered 7 original ARCMOffice illustrations.')
