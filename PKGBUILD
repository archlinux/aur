# Maintainer: Jay Chu <tothesong[at]gmail[dot]com>
# Co-Maintainer: Jesse R Codling <codling[at]umich.edu>

pkgname=visual-studio-code-cli-bin
pkgver=1.150.0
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
sha256sums_x86_64=('dcb04de173e3ab7579265b13c9b946d017404585e4e10ed3d46ad248b2c764c6')
sha256sums_aarch64=('228d8b65fdac557ee42a4a60aad72afc63f7c4bf3cd66d5c4cb67beb43a4c4d8')
sha256sums_armv7h=('d7e5087c450e7d119b518e899c1c73b4a7034f315f1fa110ca9075ceaf6399ba')


package() {
  install -Dm755 -t "${pkgdir}/usr/bin/" code
}
