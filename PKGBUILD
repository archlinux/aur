# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=localix-cli-bin
pkgver=0.14.1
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
sha256sums_x86_64=('786aaacffb0b1b53b6275b3a6b6ad5a3c40cceec6e8ee533cb1a0f676bc2164a')
sha256sums_aarch64=('79298b744f7245a1b819419384e24a25f4217d818ac76074f7b0f86204718e09')

package() {
  install -Dm755 "llx" "${pkgdir}/usr/bin/llx"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
