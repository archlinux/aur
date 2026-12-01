# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=fullsend-bin
pkgver=0.58.0
pkgrel=1
pkgdesc="Autonomous agentic engineering CLI"
arch=('x86_64' 'aarch64')
url="https://github.com/fullsend-ai/fullsend"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/fullsend_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/fullsend_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('bf2ed878f4817690b2d231db6ab7a3ee1322a6b803234b06028656dbe2b3c15f')
sha256sums_aarch64=('4fff7360bcdc20bff0e3f25fd1e67e6b43ef7a00d79578acad8b532e62876e69')

package() {
  install -Dm755 "fullsend" "${pkgdir}/usr/bin/fullsend"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
