# Maintainer: burgernado <burg at burg dot cool>

pkgname=me3-bin
pkgver=0.14.0
pkgrel=2
pkgdesc="Mod loader and instrumentation framework for FromSoftware games"
arch=('x86_64')
url="https://github.com/garyttierney/me3"
license=('MIT OR Apache-2.0')
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/me3-linux-amd64.tar.gz")
sha256sums=('0284fe3e7b223f3f8d7cfbd6011915f3916375e94f417dc266613a10adcfba17')
depends=(
  'glibc'
  'libgcc'
  'openssl-3'
  'hicolor-icon-theme'
)
makedepends=(
  'imagemagick'
)
provides=("me3=$pkgver")
conflicts=('me3')
options=('!strip' '!debug')

build() {
  cd "$srcdir"
  magick "dist/me3.ico[5]" "dist/me3-256.png"
}

package() {
  cd "$srcdir"
  install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
  install -Dm755 bin/me3 "$pkgdir/usr/bin/me3"
  install -Dm644 bin/win64/me3-launcher.exe "$pkgdir/usr/lib/me3/x86_64-windows/me3-launcher.exe"
  install -Dm644 bin/win64/me3_mod_host.dll "$pkgdir/usr/lib/me3/x86_64-windows/me3_mod_host.dll"
  install -Dm644 dist/me3-launch.desktop "$pkgdir/usr/share/applications/me3-launch.desktop"
  install -Dm644 dist/me3.xml "$pkgdir/usr/share/mime/packages/me3.xml"
  install -Dm644 dist/me3.png "$pkgdir/usr/share/icons/hicolor/128x128/apps/me3.png"
  install -Dm644 dist/me3-256.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/me3.png"
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/examples" ./*.me3
}
