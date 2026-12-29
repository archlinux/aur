# Maintainer: Hao Xiang <haoxiangzhao@outlook.com>
pkgname=deepseek-harness-uncensored-bin
pkgver=2026.12.25.0
pkgrel=1
pkgdesc="DeepSeek Harness Uncensored (DSHU) - Desktop coding agent workbench"
arch=('x86_64' 'aarch64')
url="https://github.com/Water-Run/deepseek-harness-uncensored"
license=('GPL-3.0-only')
depends=('gtk3' 'nss' 'alsa-lib' 'mesa')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!strip')

source_x86_64=("${pkgname}-${pkgver}-${CARCH}.deb::https://gh-proxy.org/https://github.com/Water-Run/deepseek-harness-uncensored/releases/download/v${pkgver}/DSHU-${pkgver}-linux-x64.deb")
source_aarch64=("${pkgname}-${pkgver}-${CARCH}.deb::https://github.com/Water-Run/deepseek-harness-uncensored/releases/download/v${pkgver}/DSHU-${pkgver}-linux-arm64.deb")

sha256sums_x86_64=('88c6f907f9cd2d604906652650c5fbcb3128081036cc24bb8ed194c758f0d19c')
sha256sums_aarch64=('be9165eb45529a42d8b5d239fe89ec6c72bf8b9201f9e27ec7d27a803dd0f027')

package() {
  cd "${srcdir}"
  ar x "${pkgname}-${pkgver}-${CARCH}.deb"
  bsdtar -xf data.tar.* -C "${pkgdir}"
}
