# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=resend-cli-bin
pkgver=2.36.0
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
sha256sums_x86_64=('02a43ac7bf6d8cda2d99be67276112a8ea0fce9a145b41c81a6ee50b46d40b5d')
sha256sums_aarch64=('6c05df4d04022068384ace276314fa86798442f64d516135b46eb3b256ebe03d')

package() {
  install -Dm755 "resend" "${pkgdir}/usr/bin/resend"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
