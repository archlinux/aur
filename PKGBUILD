# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ccswarm-bin
pkgver=0.12.0
pkgrel=1
pkgdesc="Multi-agent orchestration for Claude Code with Git worktree isolation"
arch=('x86_64' 'aarch64')
url="https://github.com/nwiizo/ccswarm"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/nwiizo/ccswarm/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ccswarm-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ccswarm-linux-arm64.tar.gz")
sha256sums=('c8c3cc0141740573295a98ecd0dffe4e63c5602814eb78817c35fb8a6fc20958')
sha256sums_x86_64=('cbe936212d5e6a495d863316413aeafe649224d829451494732213fc615f5ea1')
sha256sums_aarch64=('0c0c52a2c2a5394cb8fac1be88c1c5a43c9f37cf6f4a7562f7eef0239adc928a')

package() {
  install -Dm755 "ccswarm" "${pkgdir}/usr/bin/ccswarm"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
