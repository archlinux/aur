# Maintainer: Dominik Kummer <admin@arkades.org>

pkgname=plasma6-applets-shortcut-explorer-git
_upstream=plasma-shortcut-explorer
pkgver=0.1.5.r0.g9fb2626
pkgrel=1
pkgdesc='Search the global shortcuts configured in KDE Plasma 6'
arch=('any')
url='https://github.com/Raithlin/plasma-shortcut-explorer'
license=('MIT')
depends=('python>=3.11' 'pyside6>=6.6' 'python-dbus-next' 'qt6-wayland' 'kglobalacceld>=6')
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools>=77' 'python-wheel')
checkdepends=('dbus' 'python-coverage' 'python-pytest')
optdepends=('systemsettings: open Plasma shortcut settings from the Explorer')
provides=('plasma-shortcut-explorer')
conflicts=('plasma-shortcut-explorer')
source=("${_upstream}::git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/$_upstream"
    git describe --tags --long --match 'v[0-9]*' |
        sed -E 's/^v//; s/-([0-9]+)-g/.r\1.g/'
}

build() {
    cd "$srcdir/$_upstream"
    python -m build --wheel --no-isolation
}

check() {
    cd "$srcdir/$_upstream"
    scripts/test.sh -q
}

package() {
    cd "$srcdir/$_upstream"
    python -m installer --prefix=/usr --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
