# Maintainer: Clemens Brunner <clemens dot brunner at gmail dot com>
pkgname=python-pybv
_name=${pkgname#python-}
pkgver=0.9.0
pkgrel=1
pkgdesc="A lightweight I/O utility for the BrainVision data format"
arch=('any')
url="https://github.com/bids-standard/pybv"
license=('BSD')
groups=()
depends=('python' 'python-numpy')
makedepends=('python-build' 'python-hatchling' 'python-hatch-vcs' 'python-installer')
optdepends=()
provides=()
conflicts=()
replaces=()
backup=()
options=()
install=
changelog=
source=(https://files.pythonhosted.org/packages/source/${_name:0:1}/$_name/$_name-$pkgver.tar.gz)
noextract=()
sha256sums=('42d69939132f7e48057156ecece21ed73efc19d8e4c9eec4ee42654a9da57569')

build() {
    cd "$srcdir/$_name-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    mkdir -p "$pkgdir/usr/share/applications"
    cd "$srcdir/$_name-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
