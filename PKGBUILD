# Maintainer: Nikita Kolmogorov <support@borodutch.com>
# Made from packaging/aur/PKGBUILD in https://github.com/backmeupplz/riftdoor: packaging/publish.sh fills in the version
# and the sums from the release's signed SHA256SUMS, and pushes it here.
pkgname=riftdoor-bin
pkgver=0.1.3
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
sha256sums_x86_64=('afdef22d07da296be6dc7597744c72b79428efe9bac54ce18b94d16df1b3e800')
sha256sums_aarch64=('53332adcf93ccec93a5c27ee858014c9f387a1ec736c01376a5fdbb6d16a66c4')
sha256sums_armv7h=('3dcec850c44b8018391f9976b47d605def7d6c85d23bd4f7bd9ca0a2ea80d67f')

package() {
  tar -xf data.tar.gz -C "$pkgdir"
  install -Dm644 "$pkgdir/usr/share/doc/riftdoor/copyright" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  rm -r "$pkgdir/usr/share/doc"
}
