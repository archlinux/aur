# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=localix-cli-bin
pkgver=0.11.1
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
sha256sums_x86_64=('529bfddde97384bf5353c598f1f521d770fd4e76720bd69e026a57399035bb29')
sha256sums_aarch64=('1142f2db8a545858d3a5a933e4b1ea2bdf45a6ad5c348e3a11c5959ceed41534')

package() {
  install -Dm755 "llx" "${pkgdir}/usr/bin/llx"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
