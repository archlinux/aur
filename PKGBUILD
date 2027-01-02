# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ai-rulez-bin
pkgver=5.21.0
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
sha256sums_x86_64=('e782b41d2d1e7816e59c453ed81fe77dfea6ecdbd82d782b9ce21c6412d3c6c7')
sha256sums_aarch64=('d11ace93555499523cf579f6be300752d5e460ee914d69270116ad3861284ee6')

package() {
  install -Dm755 "ai-rulez" "${pkgdir}/usr/bin/ai-rulez"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
