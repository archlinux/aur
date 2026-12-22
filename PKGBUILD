# Maintainer: HurricanePootis <hurricanepootis@protonmail.com>
# Contributor: Jade Herd <toxicaven@disroot.org>
pkgname=vencord-installer-bin
_pkgname=Installer
pkgver=1.6.1
pkgrel=1
pkgdesc='A CLI tool for installing Vencord'
license=('GPL-3.0-only')
arch=('x86_64')
url="https://github.com/Vencord/Installer"
provides=("${pkgname::-4}")
conflicts=("${pkgname::-4}")
source=("VencordInstaller-${pkgver}::https://github.com/Vencord/Installer/releases/download/v${pkgver}/VencordInstallerCli-linux")
sha256sums=('0f0946f167c67753431aed0436d7935bab3f76a2e5d8ccfe50deb208f9d85409')

package() {
    install -Dm755 VencordInstaller-${pkgver} "${pkgdir}/usr/bin/vencordinstaller"
}

