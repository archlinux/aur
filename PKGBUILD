# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dumbproxy-bin
pkgver=1.53.0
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
sha256sums_x86_64=('943ba68ab748fcb95830e23c8ba0e941e0c4ed3a03e4ac91be000a8afff9c098')
sha256sums_aarch64=('e44d9bde52d0b748d44fe1cbc8de5f6c5fa1e68fabb80eba0889d51cf20f7c55')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/dumbproxy"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
