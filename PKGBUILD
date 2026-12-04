# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=open-max-bin
pkgver=2026.12.10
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
sha256sums_x86_64=('4c8883e9f5fe2b5f176c89550652dd0a19615064e04ed37636d5e5ed5e6b2cb4')
sha256sums_aarch64=('f8063ad82f09ace178606487d2ffc4badcbc97ddadfdeda480c9fe4e329aa238')

package() {
  cd "openmax-${CARCH}-unknown-linux-gnu"
  install -Dm755 "openmax" "${pkgdir}/usr/bin/openmax"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
