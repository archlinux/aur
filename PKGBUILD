# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kern-bin
pkgver=0.63.5
pkgrel=1
pkgdesc="Fast, rootless, daemonless container runtime and sandbox"
arch=('x86_64' 'aarch64')
url="https://github.com/getkern/kern"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/getkern/kern/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/kern-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/kern-aarch64-unknown-linux-musl.tar.gz")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('fe626028ea2521806693da44332a05fd0e52e98432bc0ec94c6cc1c75ed3c071')
sha256sums_aarch64=('781476ddd9099f43c302c73f364eec297482300da08ef9d202095ea5512e2e35')

package() {
  install -Dm755 "kern" "${pkgdir}/usr/bin/kern"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
