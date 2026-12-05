# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kimchi-bin
pkgver=1.47.1
pkgrel=1
pkgdesc="Terminal coding agent powered by Kimchi's multi-model orchestration"
arch=('x86_64' 'aarch64')
url="https://github.com/getkimchi/kimchi"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/getkimchi/kimchi/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/kimchi_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/kimchi_linux_arm64.tar.gz")
sha256sums=('f1d4bccc8cbd1beb2adee81b287ea2631c368c6c930e080b113fcd22638ca700')
sha256sums_x86_64=('f01af28be10f404de225691044c0948e9473bd65c0b9a27ea0bc1165b05c6f11')
sha256sums_aarch64=('0a1cdf5f853a57efae6591a0cc0c227cb032f0bb5fe42e733d6490eec2847fc5')

package() {
  install -Dm755 "bin/kimchi" "${pkgdir}/usr/bin/kimchi"
  install -Dm755 "share/kimchi/bin/proxy-helper" "${pkgdir}/usr/bin/proxy-helper"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
