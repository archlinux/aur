# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ai-rulez-bin
pkgver=5.19.0
pkgrel=1
pkgdesc="Author, generate and validate AI agent rules, skills and MCP configuration across coding assistants"
arch=('x86_64' 'aarch64')
url="https://github.com/Goldziher/ai-rulez"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ai-rulez_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ai-rulez_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('b4468d16a57a041fecfd1ebe9f004913233334cd68b7da46c956de7f8a76f2d2')
sha256sums_aarch64=('151194ad474ad8bf5262cf0e344168922c483848464d9720837804c1f362d3ba')

package() {
  install -Dm755 "ai-rulez" "${pkgdir}/usr/bin/ai-rulez"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
