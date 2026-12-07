# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dumbproxy-bin
pkgver=1.52.5
pkgrel=1
pkgdesc="Simple, scriptable, secure HTTP and SOCKS5 forward proxy"
arch=('x86_64' 'aarch64')
url="https://github.com/SenseUnit/dumbproxy"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/SenseUnit/dumbproxy/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/dumbproxy.linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/dumbproxy.linux-arm64")
sha256sums=('c038c0837a6bd409247675e6bca6bbe153c8c7103c077dc25d317c4b7717f807')
sha256sums_x86_64=('c67ee2955c75fb2c0cb504e778670388644c52379c4cf4f4b48dbd07460541f7')
sha256sums_aarch64=('b96a3cc4daf97296089c78da1c3de8424cbdd93e5e0f9dc6789362839f574f85')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/dumbproxy"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
