# Maintainer: Nikita Kolmogorov <support@borodutch.com>
# Made from packaging/aur/PKGBUILD in https://github.com/backmeupplz/riftdoor: packaging/publish.sh fills in the version
# and the sums from the release's signed SHA256SUMS, and pushes it here.
pkgname=riftdoor-bin
pkgver=0.3.2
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
sha256sums_x86_64=('46c2657a06d90e7c227eba7331a8b189e3264c68937e35b0c9a8d83a27e7af06')
sha256sums_aarch64=('1e5b6fad92f7d9e46e7669b9964d0bda1dbed2d9c7f4b5093abcaac0a4080b6c')
sha256sums_armv7h=('531c4535f0afc445e91b249358ed028f48b13c97a8c99262802a786a9edd5b26')

package() {
  tar -xf data.tar.gz -C "$pkgdir"
  install -Dm644 "$pkgdir/usr/share/doc/riftdoor/copyright" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  rm -r "$pkgdir/usr/share/doc"
}
