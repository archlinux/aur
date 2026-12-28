# Maintainer: Nikita Kolmogorov <support@borodutch.com>
# Made from packaging/aur/PKGBUILD in https://github.com/backmeupplz/riftdoor: packaging/publish.sh fills in the version
# and the sums from the release's signed SHA256SUMS, and pushes it here.
pkgname=riftdoor-bin
pkgver=0.3.0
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
sha256sums_x86_64=('f99f6777cf79c941327d39769b63d7b6380511599aba5aaba9e72e57d58fbb37')
sha256sums_aarch64=('0d24b64f7565aab9f5d34f3098d57ee61963c2f005d7d2ced506a79688e4b38e')
sha256sums_armv7h=('35d6d2972f44285883fdbdfdf55b029bb7c0f6b5c7a44bf5d0b4123fc6b82aa1')

package() {
  tar -xf data.tar.gz -C "$pkgdir"
  install -Dm644 "$pkgdir/usr/share/doc/riftdoor/copyright" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  rm -r "$pkgdir/usr/share/doc"
}
