# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=warp-cors-bin
pkgver=0.4.1
pkgrel=1
pkgdesc="Proxy server that adds CORS headers to proxied requests"
arch=('x86_64')
url="https://github.com/bassetts/warp-cors"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/warp-cors-${pkgver}-x86_64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('68607fb26a35d94d0fe1a7eb5c5b8e34b5979a0a9dcde8886d6d8bac413b02a9')

package() {
  install -Dm755 "warp-cors-${pkgver}-x86_64-unknown-linux-musl/warp-cors" "${pkgdir}/usr/bin/warp-cors"
  install -Dm644 "warp-cors-${pkgver}-x86_64-unknown-linux-musl/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "warp-cors-${pkgver}-x86_64-unknown-linux-musl/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
