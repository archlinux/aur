# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ai-rulez-bin
pkgver=5.20.0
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
sha256sums_x86_64=('189d6ea52ac8c12284f770bc610364939cd26f5930a0fb7793ccd4af36a90cf2')
sha256sums_aarch64=('f0a839b35e353b6a5c42916fc06d8389f85fcddbe5dc962b2aee13d90bbcde6e')

package() {
  install -Dm755 "ai-rulez" "${pkgdir}/usr/bin/ai-rulez"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
