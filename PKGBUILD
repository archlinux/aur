# Maintainer: Nikita Kolmogorov <support@borodutch.com>
# Made from packaging/aur/PKGBUILD in https://github.com/backmeupplz/riftdoor: packaging/publish.sh fills in the version
# and the sums from the release's signed SHA256SUMS, and pushes it here.
pkgname=riftdoor-bin
pkgver=0.3.1
pkgrel=1
pkgdesc='Post-quantum private network for all your devices'
arch=('x86_64' 'aarch64' 'armv7h')
url='https://riftdoor.com'
license=('MIT')
depends=('iproute2')
optdepends=('iptables: be an exit for your other devices')
provides=('riftdoor')
conflicts=('riftdoor')
options=('!debug' '!strip') # a static binary, stripped already
_release=https://github.com/backmeupplz/riftdoor/releases/download/v$pkgver
source_x86_64=("$_release/riftdoor-$pkgver-amd64.deb")
source_aarch64=("$_release/riftdoor-$pkgver-arm64.deb")
source_armv7h=("$_release/riftdoor-$pkgver-armhf.deb")
sha256sums_x86_64=('7d6aba7f8baf2dc6a6522ab7355a947495f04eaa97d650180c1fba9c114da6bf')
sha256sums_aarch64=('add5c93ab10cd1183e8d1161bd65737f15bf4d531e27a79177488b5415724279')
sha256sums_armv7h=('d2f27e78df546f96d943b5a680174499dd99ba0b06546c205446807bd9921c7c')

package() {
  tar -xf data.tar.gz -C "$pkgdir"
  install -Dm644 "$pkgdir/usr/share/doc/riftdoor/copyright" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  rm -r "$pkgdir/usr/share/doc"
}
