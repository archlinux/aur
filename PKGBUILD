# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=runn-bin
pkgver=1.12.0
pkgrel=1
pkgdesc="Run API and browser operations following a scenario"
arch=('x86_64' 'aarch64')
url="https://github.com/k1LoW/runn"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/runn_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/runn_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('953eb87d78d149ae89233842f5e16d7430781db784f763c48890ecef6f331f22')
sha256sums_aarch64=('fdd65e5fe0ae184e7ddff436ebd47eb317d93eccea4c36e5f8badfe735753be1')

package() {
  install -Dm755 "runn" "${pkgdir}/usr/bin/runn"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
