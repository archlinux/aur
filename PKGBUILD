# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cloudemu-bin
pkgver=2.15.1
pkgrel=1
pkgdesc="Local cloud provider simulator"
arch=('x86_64' 'aarch64')
url="https://github.com/stackshy/cloudemu"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cloudemu_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cloudemu_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('49d6d47e1d1a27b4db10a97dac0f24808e67dab5ce670a98dd2bfb8ad8b53e34')
sha256sums_aarch64=('67e1a14c9bd80521e66c0d13e3aff5466b90844e7d19b2dc98abf75b1e194349')

package() {
  install -Dm755 "cloudemu" "${pkgdir}/usr/bin/cloudemu"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
