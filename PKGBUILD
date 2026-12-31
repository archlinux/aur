# Maintainer: PabloLec <pablolec@pm.me>
# Template: render.sh fills in the version and the checksum of a release.
pkgname=python-recoverpy
pkgver=3.0.0
pkgrel=1
pkgdesc="Search disks, partitions and disk images for lost or deleted data"
arch=('any')
url="https://github.com/PabloLec/RecoverPy"
license=('GPL-3.0-only')
depends=('python>=3.11' 'python-textual>=8.2.8')
makedepends=('python-build' 'python-installer' 'python-hatchling')
source=("https://files.pythonhosted.org/packages/source/r/recoverpy/recoverpy-$pkgver.tar.gz")
sha256sums=('39b909c7da4894c770bf4112560309db9f28177b65146412d9de1860b73bd926')

build() {
    cd "recoverpy-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "recoverpy-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
