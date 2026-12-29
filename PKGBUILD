# Maintainer: Kriblin
pkgname=wfinfo-rs-bin
_pkgname=wfinfo-rs
pkgver=0.8.0
pkgrel=1
pkgdesc="Linux-compatible Warframe relic reward value overlay (WFinfo port) - prebuilt binary"
arch=('x86_64')
url="https://gitlab.com/kriblin-tools/wfinfo-rs"
license=('GPL-3.0-only' 'OFL-1.1')
# Tesseract/Leptonica are statically linked; only the OCR language data is needed.
depends=('glibc' 'libgcc' 'libpipewire' 'libstdc++' 'libx11' 'libxcb' 'libxkbcommon' 'mesa'
         'tesseract-data-eng' 'wayland')
optdepends=('xdg-desktop-portal: screen capture on Wayland'
            'pipewire: screen capture on Wayland')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("$_pkgname-$pkgver-x86_64-linux.tar.gz::https://gitlab.com/api/v4/projects/kriblin-tools%2Fwfinfo-rs/packages/generic/$_pkgname/$pkgver/$_pkgname-$pkgver-x86_64-linux.tar.gz")
sha256sums=('9e465dc77a44dcc1940f74a440ec3243a6c4cdbde62eb6b12f78c16ec0efb38c')

package() {
  cd "$srcdir/$_pkgname-$pkgver-x86_64-linux"
  install -Dm755 wfinfo-rs "$pkgdir/usr/bin/wfinfo-rs"
  install -Dm644 wfinfo-rs.desktop "$pkgdir/usr/share/applications/wfinfo-rs.desktop"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$_pkgname/LICENSE"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$_pkgname/fonts" fonts/*.txt
}
