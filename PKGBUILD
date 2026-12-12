# Maintainer: Kriblin
pkgname=wfinfo-ng-bin
_pkgname=wfinfo-ng
pkgver=0.2.0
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
sha256sums=('b8de654833d07afed1850ddc305ff4b3df5d9db8012d66c053fc966dbe4d694d')

package() {
  cd "$srcdir/$_pkgname-$pkgver-x86_64-linux"
  local bin
  for bin in wfinfo wfinfo-settings wfinfo-relics wfinfo-ability-timer; do
    install -Dm755 "$bin" "$pkgdir/usr/bin/$bin"
  done
  install -Dm644 wfinfo-ng.desktop "$pkgdir/usr/share/applications/wfinfo-ng.desktop"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$_pkgname/LICENSE"
}
