# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=open-max-bin
pkgver=2026.12.11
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
sha256sums_x86_64=('1e8d5dd0c8880b7ac93df5b71a06cd41462fab8bc90d668e7a6eefb48fd33685')
sha256sums_aarch64=('1fa97ca90936be89ff146bb025576d9c74e4acaf58196f3439d3f562a0bf469b')

package() {
  cd "openmax-${CARCH}-unknown-linux-gnu"
  install -Dm755 "openmax" "${pkgdir}/usr/bin/openmax"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
