# Maintainer: NullCube <nullcub3 at gmail dot com>
pkgname=vencord-installer-cli-bin
pkgdesc="A CLI Installer for Vencord, the cutest Discord client mod"
pkgrel=1
pkgver=1.6.1
url="https://github.com/Vencord/Installer"
license=('GPL3')
arch=('x86_64')
provides=("vencord-installer-cli")
source=("https://github.com/Vencord/Installer/releases/download/v$pkgver/VencordInstallerCli-linux")
sha256sums=('0f0946f167c67753431aed0436d7935bab3f76a2e5d8ccfe50deb208f9d85409')

package() {
  mv VencordInstallerCli-linux vencordinstallercli
  install -Dm755 vencordinstallercli -t "$pkgdir/usr/bin"
}
