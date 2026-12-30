# Maintainer: dax
#
# Generated from anomalyco/thermite packaging/aur by scripts/release-aur.sh, which
# sets pkgver, the release service's linux-x64 and linux-arm64 archive URLs, and
# the checksums for each release.
pkgname=thermite-bin
pkgver=0.0.8
pkgrel=1
pkgdesc='Infrastructure as code for agents'
arch=('x86_64' 'aarch64')
url='https://github.com/anomalyco/thermite'
license=('MIT')
provides=('thermite')
conflicts=('thermite')
options=('!strip' '!debug')
source_x86_64=("thermite-${pkgver}-linux-x64.tar.gz::https://anoma.ly/release/thermite/files/ba5d2b91671ca65a9bb2795f146a4a651f730551dd3e8851811a63fd39234e71/thermite-linux-x64.tar.gz")
source_aarch64=("thermite-${pkgver}-linux-arm64.tar.gz::https://anoma.ly/release/thermite/files/443339ccb90460f0daea8bf00ac193e6b06589b2abd9b3a25db6a31b39e2e391/thermite-linux-arm64.tar.gz")
sha256sums_x86_64=('ba5d2b91671ca65a9bb2795f146a4a651f730551dd3e8851811a63fd39234e71')
sha256sums_aarch64=('443339ccb90460f0daea8bf00ac193e6b06589b2abd9b3a25db6a31b39e2e391')

package() {
  install -Dm755 thermite "$pkgdir/usr/bin/thermite"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 VENDOR-LICENSE "$pkgdir/usr/share/licenses/$pkgname/VENDOR-LICENSE"
  install -Dm644 UNICODE-LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  install -Dm644 THIRD_PARTY.md "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY.md"
}
