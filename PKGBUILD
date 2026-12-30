# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=droot-bin
pkgver=0.8.0
pkgrel=1
pkgdesc="Simple chroot-based application container engine"
arch=('x86_64')
url="https://github.com/yuuki/droot"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/droot_linux_amd64.tar.gz")
sha256sums_x86_64=('f01f7d8d2fb500a59b0ba0103d5fe20f688b04974138a3d5580a6c1e64bd59ca')

package() {
  install -Dm755 "droot_linux_amd64/droot" "${pkgdir}/usr/bin/droot"
  install -Dm644 "droot_linux_amd64/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "droot_linux_amd64/LICENSE_OF_DEPENDENCIES.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "droot_linux_amd64/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
