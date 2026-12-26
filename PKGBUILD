# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=localix-cli-bin
pkgver=0.17.0
pkgrel=1
pkgdesc="Agent runtime for coding and CI"
arch=('x86_64' 'aarch64')
url="https://github.com/localixai/localix-cli"
license=('MIT')
depends=('glibc' 'libgcc' 'openssl-3')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/localix-cli-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/localix-cli-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('928b16f4fe3fc0a779eaff36791e661e637a40d1ff9fd80eea1b3b9ee18cbf06')
sha256sums_aarch64=('577f687eb71e3a4261820ec7410ed0f61f7380254c11bbd411e1535a049bd7e3')

package() {
  install -Dm755 "llx" "${pkgdir}/usr/bin/llx"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
