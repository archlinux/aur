# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=san-bin
pkgver=1.26.2
pkgrel=1
pkgdesc="Terminal agent runtime"
arch=('x86_64' 'aarch64')
url="https://github.com/genai-io/san"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/genai-io/san/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/san_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/san_linux_arm64.tar.gz")
sha256sums=('8752fcd1c04252a936db90c4285ec655d790c45f790ec6e5766927d052c9912b')
sha256sums_x86_64=('bc0c0e0ab86da8166f6211042265e599142486cd7e8987d084aef70da154636e')
sha256sums_aarch64=('4fd40e73351917c3cadb83ba3400cd97ddee82ae386d4f7e827ad6651711af75')

package() {
  install -Dm755 "san" "${pkgdir}/usr/bin/san"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
