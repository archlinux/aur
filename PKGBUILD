# Maintainer: Kriblin
pkgname=wfinfo-ng-bin
_pkgname=wfinfo-ng
pkgver=0.4.0
pkgrel=1
pkgdesc="Linux-compatible Warframe relic reward value overlay (WFinfo port) - prebuilt binary"
arch=('x86_64')
url="https://gitlab.com/kriblin-tools/wfinfo-ng"
license=('GPL-3.0-only')
# Tesseract/Leptonica are statically linked; only the OCR language data is needed.
depends=('gcc-libs' 'glibc' 'libx11' 'libxcb' 'libxkbcommon' 'libxtst' 'mesa'
         'tesseract-data-eng' 'wayland')
optdepends=('xdg-desktop-portal: screen capture on Wayland'
            'pipewire: screen capture on Wayland')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("$_pkgname-$pkgver-x86_64-linux.tar.gz::https://gitlab.com/api/v4/projects/kriblin-tools%2Fwfinfo-ng/packages/generic/$_pkgname/$pkgver/$_pkgname-$pkgver-x86_64-linux.tar.gz")
sha256sums=('78cfd35f9e8d4f6f5049e16ddca0ca5db7cd3ace6093d83f793d98362e2a6afa')

package() {
  cd "$srcdir/$_pkgname-$pkgver-x86_64-linux"
  install -Dm755 wfinfo "$pkgdir/usr/bin/wfinfo"
  install -Dm644 wfinfo-ng.desktop "$pkgdir/usr/share/applications/wfinfo-ng.desktop"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$_pkgname/LICENSE"
}
