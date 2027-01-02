# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rf-swift-bin
pkgver=4.2.0
pkgrel=1
pkgdesc="RF toolbox that deploys radio, hardware and security tools in containers"
arch=('x86_64' 'aarch64')
url="https://github.com/PentHertz/RF-Swift"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/rfswift_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/rfswift_Linux_arm64.tar.gz")
sha256sums_x86_64=('10f3ef953891c63c162fcd0284fac6ba197a4b65dadb2ce590bb5981a5fda415')
sha256sums_aarch64=('613208763fcac869eccac1b84ce944f792599e404a19384527036705eb9947c7')

package() {
  install -Dm755 "rfswift" "${pkgdir}/usr/bin/rfswift"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
