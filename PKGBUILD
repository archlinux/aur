# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=open-max-bin
pkgver=2026.12.15
pkgrel=1
pkgdesc="Minimal Rust terminal harness for coding agents, small, fast and self-extensible"
arch=('x86_64' 'aarch64')
url="https://github.com/Max17190/open-max"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/openmax-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/openmax-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('870452f4e68f18f43eda622084fa90989809c2577bbec554ba235cd6193b5337')
sha256sums_aarch64=('e0d23a2df1ae5330474c3334267c64cec93ed3d3f8fecf3ffbf9087148ec43c4')

package() {
  cd "openmax-${CARCH}-unknown-linux-gnu"
  install -Dm755 "openmax" "${pkgdir}/usr/bin/openmax"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
