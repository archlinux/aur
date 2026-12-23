# Maintainer: dax
#
# Generated from anomalyco/thermite packaging/aur by scripts/release-aur.sh, which
# sets pkgver, the release service's linux-x64 and linux-arm64 archive URLs, and
# the checksums for each release.
pkgname=thermite-bin
pkgver=0.0.7
pkgrel=1
pkgdesc='Infrastructure as code for agents'
arch=('x86_64' 'aarch64')
url='https://github.com/anomalyco/thermite'
license=('MIT')
provides=('thermite')
conflicts=('thermite')
options=('!strip' '!debug')
source_x86_64=("thermite-${pkgver}-linux-x64.tar.gz::https://anoma.ly/release/thermite/files/bf7acb442f743f5ea8040ac7525b4f660af12f13437eac268d9e4c0cc311e3ea/thermite-linux-x64.tar.gz")
source_aarch64=("thermite-${pkgver}-linux-arm64.tar.gz::https://anoma.ly/release/thermite/files/179e11edc7fb3a52c0ce998f90e09bf2a2dfbbbab8e293e291f7b854c3d7008e/thermite-linux-arm64.tar.gz")
sha256sums_x86_64=('bf7acb442f743f5ea8040ac7525b4f660af12f13437eac268d9e4c0cc311e3ea')
sha256sums_aarch64=('179e11edc7fb3a52c0ce998f90e09bf2a2dfbbbab8e293e291f7b854c3d7008e')

package() {
  install -Dm755 thermite "$pkgdir/usr/bin/thermite"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 VENDOR-LICENSE "$pkgdir/usr/share/licenses/$pkgname/VENDOR-LICENSE"
  install -Dm644 UNICODE-LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  install -Dm644 THIRD_PARTY.md "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY.md"
}
