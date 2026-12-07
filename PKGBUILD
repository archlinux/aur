# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=calabi-bin
pkgver=2.13.0
pkgrel=1
pkgdesc="Self-hosted HTTPS tunnels and private end-to-end encrypted mesh"
arch=('x86_64' 'aarch64')
url="https://github.com/calabinet/calabi"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/calabinet/calabi/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/calabi-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/calabi-linux-arm64.tar.gz")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('d82aa35cf2e05fef9f8aebde17f3276d1594c4b9e684e6b27246e82ea17b8fcd')
sha256sums_aarch64=('1cd886b8baab02062b202ff88b55a9e19abce0d531a2c79731a4f38b3665ae81')

package() {
  install -Dm755 "calabi" "${pkgdir}/usr/bin/calabi"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
