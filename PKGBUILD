# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zxcvbn-go-bin
pkgver=1.0.4
pkgrel=1
pkgdesc="Realistic password strength estimator, Go port of zxcvbn (CLI)"
arch=('x86_64' 'aarch64')
url="https://github.com/ccojocar/zxcvbn-go"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/zxcvbn-go_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/zxcvbn-go_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('d57e9888af4218242b2b7116473ec3aa28c7e7b711bd0899d38d5b8cc0dc57f9')
sha256sums_aarch64=('7c86e21292d0cb32de9518d9fdd5b6ae6782901d04035fd90d93c10b2402e61a')

package() {
  install -Dm755 "zxcvbn-go" "${pkgdir}/usr/bin/zxcvbn-go"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
