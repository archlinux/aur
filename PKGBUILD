# Maintainer: daddodev <daddodev at gmail dot com>
# The release workflow fills in pkgver and the sdist's checksum, and publishes
# this as python-traykit on the AUR.
pkgname=python-traykit
_name=traykit
pkgver=0.1.1
pkgrel=1
pkgdesc="System tray icons for asyncio programs on Linux, Windows and macOS"
arch=("any")
url="https://github.com/daddodev/traykit"
license=("MIT")
depends=(
    "python"
    "python-dbus-fast"
    "python-pillow"
)
makedepends=(
    "python-build"
    "python-installer"
    "python-uv-build"
)
source=("https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz")
sha256sums=("db9077b4de514fe2f85d0d1ab8c3a968b52a233b8b9b36719759844e31552762")

build() {
    cd "$_name-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$_name-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
