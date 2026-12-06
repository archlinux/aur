# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dumbproxy-bin
pkgver=1.52.4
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
sha256sums_x86_64=('75933f45b18d72d110ed0a33f4e83c2694e4c17cccf950904a79d0c25df99c50')
sha256sums_aarch64=('294d9308272584519e5c2d9ced148ad6c5abf96c81965f17fde55cc86579214e')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/dumbproxy"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
