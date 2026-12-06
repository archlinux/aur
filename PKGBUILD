# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=projectatlas-bin
pkgver=0.5.1
pkgrel=1
pkgdesc="Repository map for AI coding agents that saves tokens"
arch=('x86_64')
url="https://github.com/styler-ai/ProjectAtlas"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/projectatlas-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('dd1d502dff0bbe0f0cb22e5f1fdbc6884e5e133b463f189d0b0f52e6980d3c99')

package() {
  install -Dm755 "projectatlas/projectatlas" "${pkgdir}/usr/bin/projectatlas"
  install -Dm644 "projectatlas/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "projectatlas/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
