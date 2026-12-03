# Maintainer: Jay Chu <tothesong[at]gmail[dot]com>
# Co-Maintainer: Jesse R Codling <codling[at]umich.edu>

pkgname=visual-studio-code-cli-bin
pkgver=1.149.0
pkgrel=1
pkgdesc="The Visual Studio Code Server is a service you can run on a remote development machine, like your desktop PC or a virtual machine (VM)."
arch=('x86_64' 'aarch64' 'armv7h')
url="https://code.visualstudio.com/"
license=('custom: Microsoft EULA')
provides=('code' 'vscode')
conflicts=('code' 'vscode')
source_x86_64=(code_cli_x64_${pkgver}.tar.gz::https://update.code.visualstudio.com/${pkgver}/cli-linux-x64/stable)
source_aarch64=(code_cli_arm64_${pkgver}.tar.gz::https://update.code.visualstudio.com/${pkgver}/cli-linux-arm64/stable)
source_armv7h=(code_cli_armhf_${pkgver}.tar.gz::https://update.code.visualstudio.com/${pkgver}/cli-linux-armhf/stable)
sha256sums_x86_64=('190cf1e8f43d26c58f1871055e3ae8313c3093975441e23d9a489475738e1385')
sha256sums_aarch64=('0aa92e15540708e3dfdeac2469f9d5943aa548aa9bbac0d843e25e5c6d17c4ba')
sha256sums_armv7h=('f5a0bed17d3a72b5453bf347f7ecab4a14e7c3dc2ff4d9a3a2f7eac7c7256113')


package() {
  install -Dm755 -t "${pkgdir}/usr/bin/" code
}
