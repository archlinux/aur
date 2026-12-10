# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=buggregator-bin
pkgver=2.20.0
pkgrel=1
pkgdesc="Local debugging server that collects errors, dumps, emails, logs and profiles in one binary"
arch=('x86_64' 'aarch64')
url="https://github.com/buggregator/server"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/buggregator/server/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/buggregator-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/buggregator-linux-arm64")
sha256sums=('33ea533d6f7b831edfe84224e307e4760a84d2f0b133c9e8eee994af0c79c9c2')
sha256sums_x86_64=('c5f851f2c112de9eeae2c006993071f08da3e6abc4711e32d1ac0e991838f09b')
sha256sums_aarch64=('3360083a6db99318b4b35f62f44eb42bb1c503397406c1f7d24660fbd2aed65e')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/buggregator"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
