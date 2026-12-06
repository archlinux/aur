# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rstrace-bin
pkgver=0.10.0
pkgrel=1
pkgdesc="System call tracer like strace, written in Rust"
arch=('x86_64')
url="https://github.com/thundergolfer/rstrace"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/thundergolfer/rstrace/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/rstrace-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('5246cd06cb36b742d8924c5fcf07a8244e24534fcbd2d21e6308a217b99516b2')
sha256sums_x86_64=('ef7a909c5f476aa528ffa61d9bf44f94ca8c812df2eb544b7322d19bc7ed3ca2')

package() {
  install -Dm755 "rstrace" "${pkgdir}/usr/bin/rstrace"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
