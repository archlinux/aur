# Maintainer: BurekOne <zaludjenik at hotmail dot com>

pkgname=mageguild-linux
_pkgname=mageguild
pkgver=2.0.3
pkgrel=1
pkgdesc="Mage Guild, a freeware fantasy roguelike by Lukos Software, with its level editor, run under Mono"
arch=('any')
url="https://www.roguebasin.com/index.php/Mage_Guild"
license=('LicenseRef-freeware')
depends=('mono' 'ttf-liberation')
makedepends=('python')
# The Lukos Software site is gone; this is the original 2.0.3 download as saved by the Wayback Machine.
source=("MageGuildv$pkgver.zip::https://web.archive.org/web/20160312005831id_/http://www.lukossoftware.com/Downloads/MageGuildv$pkgver.zip"
        'mageguild.sh'
        'mageguild.desktop'
        'mageguild-editor.desktop'
        'extract-icon.cs')
noextract=("MageGuildv$pkgver.zip")
sha256sums=('ea908580c515e05959473336af8472b9e55ca2a239e4b8414a6ae12258dfce20'
            '85e097152c0c4728e03511d9acf0d11b7bed813c4bcb4c3895b5b506f2a947b6'
            '61245d1ca2e35c565e49000da6886d1376b97ae336877b036c817e1470ab6ad1'
            '1e71b890254ea08f9615a9fb56ad2b59a380d755858f134b9100d9849ffbc653'
            '5d542fdac27c7bdb06df94426b5a50d5fbcce0887699280299119d38a1cc816a')

prepare() {
  rm -rf game && mkdir game
  bsdtar -xf "MageGuildv$pkgver.zip" -C game --strip-components=0
  # Use the folder that holds MageGuild.exe, whether or not the zip has a top-level folder.
  _dir=$(dirname "$(find game -name MageGuild.exe | head -n1)")
  [ "$_dir" = game ] || { mv "$_dir" game.tmp && rm -rf game && mv game.tmp game; }

  # Mono's GDI+ cannot draw onto 16-bit bitmaps, which the game's Phasma.dll uses for
  # its off-screen buffers ("Not enough memory" crash on start). Switch the three
  # Format16bppRgb565 constants (ldc.i4 0x21006) to Format32bppRgb (0x22009).
  python3 - game/Phasma.dll <<'PY'
import sys
p = sys.argv[1]
b = open(p, 'rb').read()
old, new = bytes.fromhex('2006100200'), bytes.fromhex('2009200200')
if b.count(old) != 3:
    sys.exit('Phasma.dll: expected 3 places to patch, found %d' % b.count(old))
open(p, 'wb').write(b.replace(old, new))
PY
}

build() {
  mcs -nologo -r:System.Drawing -out:extract-icon.exe extract-icon.cs
  mono extract-icon.exe game/MageGuild.exe mageguild.png
}

package() {
  install -d "$pkgdir/opt/$_pkgname"
  cp -r --no-preserve=mode,ownership game/. "$pkgdir/opt/$_pkgname/"
  find "$pkgdir/opt/$_pkgname" -type d -exec chmod 755 {} +
  find "$pkgdir/opt/$_pkgname" -type f -exec chmod 644 {} +

  install -Dm755 mageguild.sh "$pkgdir/usr/bin/mageguild"
  ln -s mageguild "$pkgdir/usr/bin/mageguild-editor"
  install -Dm644 mageguild.desktop mageguild-editor.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 mageguild.png "$pkgdir/usr/share/icons/hicolor/32x32/apps/mageguild.png"
}
