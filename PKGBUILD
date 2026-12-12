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
    'iproute2'
    'libglvnd'
    'libx11'
    'libxcursor'
    'libxi'
    'libxinerama'
    'libxrandr'
    'libxxf86vm'
    'systemd'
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
    "${pkgbase}.sh"
    "${pkgbase}.desktop"
)
sha256sums=(
    '7a30db5beb07abf7432abc975d9e5ba97b3227daf6c431da3f07841633872f2b'
    '4bd413089902db6877c284ef7aead5ffc6d51aab952e04e86c0e9e9c67df115e'
    'd68f4b6e35030400f8368dcc902a96ffb2d2f45b3a47eaa9246be8918df9d72d'
)

package() {
    bsdtar --no-same-owner -xf data.tar.xz -C "$pkgdir" ./usr
    install -d "$pkgdir/usr/lib/${pkgbase}"
    mv "$pkgdir/usr/bin/${pkgbase}" "$pkgdir/usr/lib/${pkgbase}/"
    install -m755 "${pkgbase}.sh" "$pkgdir/usr/bin/${pkgbase}"
    install -m644 "${pkgbase}.desktop" "$pkgdir/usr/share/applications/${pkgbase}.desktop"
}
