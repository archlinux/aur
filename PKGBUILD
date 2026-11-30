# Maintainer: Patryk Rozanski <rozanski.patryk@gmail.com>

pkgname=hackerrank-desktop
pkgver=1.0.0
pkgrel=1
pkgdesc="Linux launcher and isolated Wine environment for HackerRank Desktop"
arch=('any')
url="https://github.com/Irfrit/hackerrank-desktop"
license=('MIT')
depends=(
    'bash'
    'desktop-file-utils'
    'gst-libav'
    'gst-plugins-bad'
    'gst-plugins-good'
    'gst-plugins-ugly'
    'hicolor-icon-theme'
    'wine'
    'winetricks'
    'xdg-utils'
)
optdepends=(
    'xorg-xrandr: automatic display resolution detection on X11 and Xwayland'
    'v4l-utils: webcam diagnostics (v4l2-ctl)'
    'libnotify: desktop notifications during first-time setup'
    'zenity: graphical file picker for selecting the installer (GTK/GNOME/Hyprland)'
    'kdialog: graphical file picker for selecting the installer (KDE Plasma)'
)
backup=('etc/hackerrank-desktop/config.env')
install="${pkgname}.install"
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('ca73a23024fe44b2bab55b1d1a242857c5d1b9e87f30c825d46c8d49cff15efe')

package() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    make DESTDIR="${pkgdir}" PREFIX=/usr install
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
