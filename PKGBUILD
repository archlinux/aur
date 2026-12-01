pkgname=sharpselecta-bin
pkgver=1.1.1
pkgrel=1
pkgdesc='Cross-platform music player written in .NET'
arch=('x86_64')
url='https://github.com/ghorshy/SharpSelecta'
license=('MIT')
depends=('alsa-lib' 'fontconfig' 'gcc-libs' 'glibc' 'icu' 'libice' 'libsm' 'libx11' 'openssl')
optdepends=('ffmpeg: file type conversion'
  'libpulse: output device switching through pactl'
  'glib2: moving converted originals to the trash')
provides=('sharpselecta')
conflicts=('sharpselecta')
options=('!strip' '!debug')
source=("https://github.com/ghorshy/SharpSelecta/releases/download/v$pkgver/SharpSelecta-$pkgver-linux-x64.tar.gz"
  "LICENSE-$pkgver::https://raw.githubusercontent.com/ghorshy/SharpSelecta/v$pkgver/LICENSE"
  "metainfo-$pkgver.xml::https://raw.githubusercontent.com/ghorshy/SharpSelecta/v$pkgver/packaging/linux/io.github.ghorshy.SharpSelecta.metainfo.xml")
sha256sums=('2ded08fab7d2aa2133c048880d5d07232a3bf75cc5274530b878a925573272e7'
            '769dfa6d460c266bc5e06f0346ae9c3167e7738213636963c58ea532dc04b19d'
            '75b5019daef592bbc17df4b429bab69b9c8246559e81738861b9e304ff21c472')

package() {
  cd "SharpSelecta-$pkgver-linux-x64"
  install -Dm755 sharpselecta -t "$pkgdir/usr/lib/sharpselecta/"
  install -Dm755 ./*.so -t "$pkgdir/usr/lib/sharpselecta/"
  install -d "$pkgdir/usr/bin"
  ln -s /usr/lib/sharpselecta/sharpselecta "$pkgdir/usr/bin/sharpselecta"
  install -Dm644 io.github.ghorshy.SharpSelecta.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 io.github.ghorshy.SharpSelecta.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
  install -Dm644 "$srcdir/metainfo-$pkgver.xml" "$pkgdir/usr/share/metainfo/io.github.ghorshy.SharpSelecta.metainfo.xml"
  install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
