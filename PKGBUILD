# Maintainer: lumexren <https://github.com/lumexren>

pkgname=droidloom-keymapper-bin
pkgver=1.0.0
pkgrel=2
pkgdesc="Host-side keyboard-to-touch keymapper for Droidloom on Linux (prebuilt release archive)"
arch=('any')
url="https://github.com/lumexren/droidloom-keymapper"
license=('GPL-3.0-only')
depends=(
    'python'
    'python-pyqt6'
    'python-evdev'
    'python-pillow'
    'android-tools'
    'scrcpy'
)
optdepends=(
    'python-gobject: KDE Plasma 6 focus tracking & overlay sync'
    'spectacle: live screenshot capture on KDE Plasma'
    'grim: live screenshot capture on Hyprland/Sway/Niri/wlroots'
    'gnome-screenshot: live screenshot capture on GNOME'
)
provides=('droidloom-keymapper')
conflicts=('droidloom-keymapper')
install=droidloom-keymapper.install
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/${pkgver}/droidloom-keymapper-${pkgver}.tar.gz")
sha256sums=('dab1488858879b36ad1e9318a0c0cc3a0f781f38f7edaadece860f2e75e2791d')

package() {
    cd "$srcdir/droidloom-keymapper-${pkgver}"

    install -d "$pkgdir/usr/share/droidloom-keymapper"
    install -Dm644 *.py "$pkgdir/usr/share/droidloom-keymapper/"
    chmod 755 "$pkgdir/usr/share/droidloom-keymapper/droidloom_keymapper.py"

    install -Dm755 packaging/droidloom-keymapper.sh "$pkgdir/usr/bin/droidloom-keymapper"
    install -Dm644 assets/droidloom-keymapper.desktop "$pkgdir/usr/share/applications/droidloom-keymapper.desktop"
    install -Dm644 assets/droidloom-keymapper.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/droidloom-keymapper.svg"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
