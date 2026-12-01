# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ratisui-bin
pkgver=0.6.3
pkgrel=1
pkgdesc="Redis client for the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/honhimw/ratisui"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ratisui-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ratisui-linux-aarch64.tar.gz")
sha256sums_x86_64=('407b3f50f7878e7fd7b51646129109efea05fab7055baafeec0a6bfa212ac092')
sha256sums_aarch64=('fdfb3093ae9e00e24aa7e5b720cb158a1dde1b5b538db3d381035759bd1f9e77')

package() {
  install -Dm755 "ratisui" "${pkgdir}/usr/bin/ratisui"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
