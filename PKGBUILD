# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=corvid-lang-bin
pkgver=0.2.1
pkgrel=1
pkgdesc="Programming language that checks your AI before it runs"
arch=('x86_64')
url="https://github.com/Micrurus-Ai/Corvid-lang"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/Micrurus-Ai/Corvid-lang/v${pkgver}/LICENSE")
sha256sums=('48a0f393143d8f884273ef484c6d753c0a27486d6d775aebb8c63fde12281550')
sha256sums_x86_64=('46b1558223aa9b1a01acfa313b14f2696c514407b70f0d743b0f825247192f95')
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/corvid-x86_64-unknown-linux-gnu.tar.gz")

package() {
  install -Dm755 "corvid-x86_64-unknown-linux-gnu/bin/corvid" "${pkgdir}/usr/bin/corvid"
  install -Dm644 "corvid-x86_64-unknown-linux-gnu/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
