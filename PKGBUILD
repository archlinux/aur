# Maintainer: Jay Chu <tothesong[at]gmail[dot]com>
# Co-Maintainer: Jesse R Codling <codling[at]umich.edu>

pkgname=visual-studio-code-cli-bin
pkgver=1.149.1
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
sha256sums_x86_64=('99c0a2e5000b4a11b18c87b2dd6dfbc87a56625390ee5f1ad006f5c415827a15')
sha256sums_aarch64=('3a2117557d053db9da8a2b4a3913869673bcc2ba8161e2de5c2c285ec55b7fd3')
sha256sums_armv7h=('08b8c5cf5b7fd02b7cdc3e4a9d6f7e8a3f64f6e0b5733af9b938513c01f0b020')


package() {
  install -Dm755 -t "${pkgdir}/usr/bin/" code
}
