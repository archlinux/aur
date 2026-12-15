# Maintainer: Marko Zivic <marko.b.zivic@gmail.com>
pkgname=donacord-installer
pkgver=1.6.1
pkgrel=1
pkgdesc="Installer script for donacord - The most feature rich Discord/Fluxer/Spacebar TUI client."
arch=('any')
url="https://github.com/sparklost/donacord"
license=('LicenseRef-SparkLost')
provides=('donacord-installer')
conflicts=('donacord-installer')
depends=('curl' 'bash')
makedepends=()
optdepends=('xclip: clipboard support on X11'
            'wl-clipboard: clipboard support on Wayland'
            'aspell: spellchecking'
            'yt-dlp: youtube support'
            'mpv: youtube in native player'
            'imagemagick: make notification images round'
            'gtk3: for donacord-gui'
            'libgirepository: required if building donacord-gui')
source=("install.sh::https://raw.githubusercontent.com/sparklost/donacord/main/tools/install.sh")
sha256sums=('SKIP')

package() {
    install -Dm755 "${srcdir}/install.sh" "${pkgdir}/usr/bin/donacord-installer"
}
