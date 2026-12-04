# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=z-base-32-bin
pkgver=0.1.5
pkgrel=1
pkgdesc="z-base-32: human-oriented base-32 encoding"
arch=('x86_64')
url="https://github.com/matusf/z-base-32"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/z-base-32-x86_64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('3ca52a3a20c13385aca6ea6ae270b5d48ddf5db3d71a18499f2c4d5c2674c327')

package() {
  install -Dm755 "z-base-32-x86_64-unknown-linux-gnu/zbase32" "${pkgdir}/usr/bin/zbase32"
  install -Dm644 "z-base-32-x86_64-unknown-linux-gnu/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "z-base-32-x86_64-unknown-linux-gnu/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
