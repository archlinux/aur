# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=open-max-bin
pkgver=2026.12.23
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
sha256sums_x86_64=('a1ffd40ccf6e5a04eb0a6a4b06ee4c0d27e8f1b564e92062d1cdc99c7df212db')
sha256sums_aarch64=('d90b4bd2a0b36a28e6c6c470de0e2cb5f7bebde26fd4904a2c56b1b961fd6ba0')

package() {
  cd "openmax-${CARCH}-unknown-linux-gnu"
  install -Dm755 "openmax" "${pkgdir}/usr/bin/openmax"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
