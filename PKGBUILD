# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=go-test-coverage-bin
pkgver=2.23.1
pkgrel=1
pkgdesc="Report when Go test coverage falls below a threshold"
arch=('x86_64' 'aarch64')
url="https://github.com/vladopajic/go-test-coverage"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/vladopajic/go-test-coverage/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/go-test-coverage_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/go-test-coverage_v${pkgver}_linux_arm64.tar.gz")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('2b5cdd5e46fd2246f36e651b5cae4f6d67844ea262f634a815a2b15346507efe')
sha256sums_aarch64=('883c44ddc5f4ca7cf237f44de60f252d5d9ce8fa78a611bd8a5b5558aa76133f')

package() {
  install -Dm755 "go-test-coverage" "${pkgdir}/usr/bin/go-test-coverage"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
