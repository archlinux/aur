# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cctrail-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="Active time, tokens and estimated cost per project from the local history of Claude Code, Codex, pi"
arch=('x86_64' 'aarch64')
url="https://github.com/vladkens/cctrail"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cctrail-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cctrail-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('08e1cd4025b57561c1a44819744b5cb67196256dc73f5017153539ad7f72b2b8')
sha256sums_aarch64=('07d5627bdb00236e3478cc188283998ec5aa2b6210615a1f7ae546a75a7d30fc')

package() {
  install -Dm755 "cctrail" "${pkgdir}/usr/bin/cctrail"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "readme.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
