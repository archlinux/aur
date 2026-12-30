# Maintainer: Joy Jasper <0x73757375@gmail.com>
# Contributor: Ahmed Saad
pkgname=g502-hub
pkgver=1.0.0
pkgrel=1
pkgdesc="Unofficial G HUB alternative for Logitech G502 mice: DPI, lighting, buttons, macros, profiles and game rules"
arch=('any')
url="https://github.com/Ahmedxsaad/g502-hub"
license=('GPL-3.0-or-later')
depends=('python' 'pyside6' 'qt6-svg' 'python-numpy' 'python-gobject' 'python-dbus-fast' 'python-evdev'
         'libxkbcommon' 'gstreamer' 'gst-plugins-base' 'gst-plugin-pipewire' 'libpulse' 'hicolor-icon-theme')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel'
             'clang' 'llvm' 'lld')
checkdepends=('python-pytest')
optdepends=('steam: game detection, cover art colors and the LIGHTSYNC bridge for Proton games'
            'python-lupa: Lua scripts')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")  # made by tools/source-archive.sh
sha256sums=('94183e592914797a449c9ebdbc701fa1e4aceb381e9c05abaf20731b0dd3891c')

build() {
    cd "$pkgname-$pkgver"
    sh bridge/logitechled/build.sh   # LogitechLed.dll for Proton games (Windows DLLs, built with clang)
    python -m build --wheel --no-isolation
}

check() {
    cd "$pkgname-$pkgver"
    # The parts that need no mouse, desktop session or D-Bus
    python -m pytest -q tests/test_onboard.py tests/test_lightfx.py tests/test_rules.py tests/test_sharing.py
}

package() {
    cd "$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 udev/70-g502-hub.rules "$pkgdir/usr/lib/udev/rules.d/70-g502-hub.rules"
    install -Dm644 packaging/g502-hub.desktop "$pkgdir/usr/share/applications/g502-hub.desktop"
    install -Dm644 g502hub/gui/assets/logo.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/g502-hub.svg"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
