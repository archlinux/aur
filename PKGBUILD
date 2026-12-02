# Maintainer: NullCube <nullcub3 at gmail dot com>
pkgname=vencord-installer-cli-bin
pkgdesc="A CLI Installer for Vencord, the cutest Discord client mod"
pkgrel=1
pkgver=1.5.2
url="https://github.com/Vencord/Installer"
license=('GPL3')
arch=('x86_64')
provides=("vencord-installer-cli")
source=("https://github.com/Vencord/Installer/releases/download/v$pkgver/VencordInstallerCli-linux")
sha256sums=('09682ef8d24df32f51353244e66700eede8f26b7e02ba1041392c841af44e3da')

package() {
  mv VencordInstallerCli-linux vencordinstallercli
  install -Dm755 vencordinstallercli -t "$pkgdir/usr/bin"
}
