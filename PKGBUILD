# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ai-rulez-bin
pkgver=5.16.0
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
sha256sums_x86_64=('514f483e5a50c75ba9705361236c8e5e979a0f51be2a8dfb5bb49ef22bb5d68d')
sha256sums_aarch64=('f0792ef944e6274493a958f69baa14213a2c6060b140a3d62a26e8ff31de08b2')

package() {
  install -Dm755 "ai-rulez" "${pkgdir}/usr/bin/ai-rulez"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
