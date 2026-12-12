# Maintainer: Yevhen Hurynovych <support@stfalcon.com>
# Contributor: Alexander Hrinchuk <agrynchuk@gmail.com>

pkgbase='ukrainealarm-client-gui'
pkgname="${pkgbase}-bin"
pkgver=0.1.1
pkgrel=1
pkgdesc="Graphical interface for the UkraineAlarm client"
arch=('x86_64')
url="https://www.ukrainealarm.com/linux-app"
license=('LicenseRef-custom')
depends=(
    'dbus'
    'glibc'
    'libglvnd'
    'libx11'
    'libxcursor'
    'libxi'
    'libxinerama'
    'libxrandr'
    'libxxf86vm'
    'ukrainealarm-client>=0.2.0'
)
optdepends=(
    'xorg-xwayland: run the GUI in a Wayland session'
    'gnome-shell-extension-appindicator: enable this extension to access the system tray menu in GNOME'
)
provides=("${pkgbase}=${pkgver}")
conflicts=("${pkgbase}")
options=('!strip')
source=(
    "https://apt.ukrainealarm.com/pool/main/u/${pkgbase}/${pkgbase}_${pkgver}-0~bullseye0_amd64.deb"
)
sha256sums=(
    '7a30db5beb07abf7432abc975d9e5ba97b3227daf6c431da3f07841633872f2b'
)

package() {
    bsdtar --no-same-owner -xf data.tar.xz -C "$pkgdir" ./usr
    sed -i 's/^Categories=.*/Categories=Network;/' "$pkgdir/usr/share/applications/${pkgbase}.desktop"
}
