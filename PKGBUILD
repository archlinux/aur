# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=resend-cli-bin
pkgver=2.31.0
pkgrel=1
pkgdesc="Command-line interface for the Resend email API"
arch=('x86_64' 'aarch64')
url="https://github.com/resend/resend-cli"
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/resend/resend-cli/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/resend-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/resend-linux-arm64.tar.gz")
sha256sums=('1959acb1978684aadd7cee9f1510fd9ea31bedac0bc4223de1fe5d2381f300c8')
sha256sums_x86_64=('c9ee725e054de5d469a48c69d75d1418c1efb70145d919244c0cb220a4b10c75')
sha256sums_aarch64=('ecdc41b6c4f636254914ba55b9fa823f5cde9448b23a0ac77171678ac586ea5e')

package() {
  install -Dm755 "resend" "${pkgdir}/usr/bin/resend"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
