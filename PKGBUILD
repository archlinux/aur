# Maintainer: Vasjan Çupri <vasjancupri04@gmail.com>
pkgname=joy2con-git
_pkgname=joy2con
pkgver=0.1.0b1.r5.gcd7bd70
pkgrel=1
pkgdesc="Switch 2 Joy-Con driver: pairs them over Bluetooth LE and presents them as Switch controllers to games, Steam and Wine"
arch=('any')
url="https://github.com/v4sj4n/joy2con"
license=('GPL-3.0-or-later')
depends=('python' 'python-bleak' 'python-pycryptodome' 'bluez' 'polkit')
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
optdepends=(
    'pyside6: KDE/Qt app'
    'kirigami: KDE/Qt app'
    'kirigami-addons: KDE/Qt app'
    'qqc2-desktop-style: KDE/Qt app'
    'python-gobject: GNOME app (JoyCons2)'
    'gtk4: GNOME app (JoyCons2)'
    'libadwaita: GNOME app (JoyCons2)'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
install=joy2con.install
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
    cd "$_pkgname"
    git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
    cd "$_pkgname"
    python -m build --wheel --no-isolation
}

package() {
    cd "$_pkgname"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 data/joy2con.service "$pkgdir/usr/lib/systemd/user/joy2con.service"
    install -Dm644 data/joy2con.desktop "$pkgdir/usr/share/applications/joy2con.desktop"
    install -Dm644 data/joy2con-tray.desktop "$pkgdir/usr/share/joy2con/joy2con-tray.desktop"
    install -Dm644 data/70-joy2con.rules "$pkgdir/usr/lib/udev/rules.d/70-joy2con.rules"
    install -Dm644 joy2con/data/joy2con.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/joy2con.svg"
    install -Dm755 gnome/joycons.py "$pkgdir/usr/share/joy2con/gnome/joycons.py"
    install -Dm644 gnome/local.joycons.App.desktop "$pkgdir/usr/share/applications/local.joycons.App.desktop"
    sed -i 's|@DIR@|/usr/share/joy2con/gnome|' "$pkgdir/usr/share/applications/local.joycons.App.desktop"
}
