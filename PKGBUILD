# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dingtalk-workspace-cli-bin
pkgver=1.0.74
pkgrel=1
pkgdesc="DingTalk Workspace is an officially open-sourced cross-platform CLI tool from DingTalk"
arch=('x86_64' 'aarch64')
url="https://github.com/DingTalk-Real-AI/dingtalk-workspace-cli"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dws-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/dws-linux-arm64.tar.gz")
sha256sums_x86_64=('bb763cf81661c0d3e32120846bfdea4fc53de3ad2ce7ba455da28be01e9c0934')
sha256sums_aarch64=('c0266a6384775d3512b114407a1238a7eb64f33bf52e9fc692dac0952df40579')

package() {
  install -Dm755 "./dws" "${pkgdir}/usr/bin/dws"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
