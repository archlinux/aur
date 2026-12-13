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
        'extract-icon.cs'
        'patch-phasma.py'
        'glyph-cache.cs')
noextract=("MageGuildv$pkgver.zip")
sha256sums=('ea908580c515e05959473336af8472b9e55ca2a239e4b8414a6ae12258dfce20'
            '85e097152c0c4728e03511d9acf0d11b7bed813c4bcb4c3895b5b506f2a947b6'
            '61245d1ca2e35c565e49000da6886d1376b97ae336877b036c817e1470ab6ad1'
            '1e71b890254ea08f9615a9fb56ad2b59a380d755858f134b9100d9849ffbc653'
            '5d542fdac27c7bdb06df94426b5a50d5fbcce0887699280299119d38a1cc816a'
            'af04c2df2b0a8a607e3921d40a883a24c0ac7d600735192d4cc4a575f13ca399'
            '7fecec4ccb7708003c3ccce1ac8290537ca704b98d7c5fb48d9e742cd9f073f2')

prepare() {
  rm -rf game && mkdir game
  bsdtar -xf "MageGuildv$pkgver.zip" -C game --strip-components=0
  # Use the folder that holds MageGuild.exe, whether or not the zip has a top-level folder.
  _dir=$(dirname "$(find game -name MageGuild.exe | head -n1)")
  [ "$_dir" = game ] || { mv "$_dir" game.tmp && rm -rf game && mv game.tmp game; }

  # Phasma.dll, the game's drawing library, needs fixes to draw correctly and quickly under
  # Mono (see patch-phasma.py): disassemble it, patch the IL, and reassemble it. The patched
  # library uses PhasmaMono.dll, which build() compiles from glyph-cache.cs.
  rm -rf phasma && mkdir phasma
  cd phasma
  monodis --output=Phasma.il ../game/Phasma.dll
  python3 ../patch-phasma.py Phasma.il
  ilasm /dll /quiet /output:../game/Phasma.dll Phasma.il
}

build() {
  mcs -nologo -optimize -target:library -r:System.Drawing -out:game/PhasmaMono.dll glyph-cache.cs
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
