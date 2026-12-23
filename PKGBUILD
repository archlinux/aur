# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=frontier-bin
pkgver=0.125.1
pkgrel=1
pkgdesc="User management platform for identity, access and billing"
arch=('x86_64' 'aarch64')
url="https://github.com/raystack/frontier"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/frontier_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/frontier_Linux_arm64.tar.gz")
sha256sums_x86_64=('4000f884483520916d209b388a16ef9fa26af4befffaaac5059a98b66a77f8ba')
sha256sums_aarch64=('3afbc9a394bcd6acae88389ae988b00478ac035d4cac975032c49f180b0e9089')

package() {
  install -Dm755 "frontier" "${pkgdir}/usr/bin/frontier"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
