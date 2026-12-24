# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=threat-finder-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="Find CVEs in services running on a host"
arch=('x86_64' 'aarch64')
url="https://github.com/offseq/threat-finder"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/threat-finder-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/threat-finder-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('b64fe01d9b9dc8dc7f4ad1b684ad2943efdab1f1c3b3e577a12e509ae8ddc79c')
sha256sums_aarch64=('377fa8c2d4caee0038d57e7b756f5ea3d95f500421153a91545e0316a35013c0')

package() {
  install -Dm755 "threat-finder" "${pkgdir}/usr/bin/threat-finder"
  install -Dm644 "LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
