# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kimun-bin
pkgver=0.26.0
pkgrel=1
pkgdesc="A terminal-based Markdown note taking app that combines an interactive TUI with a scriptable CLI"
arch=('x86_64' 'aarch64')
url="https://github.com/nico2sh/kimun"
license=('MIT')
depends=('glibc' 'libgcc' 'openssl-3')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_tag="kimun-notes-v${pkgver}"
_dl="${url}/releases/download/${_tag}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/nico2sh/kimun/${_tag}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/kimun-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/kimun-linux-arm64.tar.gz")
sha256sums=('92915d0f2c5e1fbc3c7e8966b46759f8d0504f1501fb7912fb4b79cfdbc54c0e')
sha256sums_x86_64=('dd8d18794a291922044ecbd1bd5b1dbc1819f7cc0d5a366689f0a4f41936ca6c')
sha256sums_aarch64=('c3feda460b586be88ce954c27c977ca3fb696fc65bf32ca7a4d142e2b72fc371')

package() {
  install -Dm755 "kimun" "${pkgdir}/usr/bin/kimun"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
