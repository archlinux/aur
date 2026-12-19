# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-pyspike
pkgver=0.9.0
pkgrel=1
pkgdesc='Spike train synchrony and distance metrics'
arch=(x86_64)
url=https://github.com/mariomulansky/PySpike
license=(BSD-2-Clause)
depends=(python python-numpy glibc)
makedepends=(python-build python-installer python-wheel python-setuptools cython)
checkdepends=(python-pytest python-scipy)
source=('python-pyspike-0.9.0.tar.gz::https://github.com/mariomulansky/PySpike/archive/refs/tags/v0.9.0.tar.gz')
sha256sums=(9531c3aa4bb648a517d440724341ebce4baabc582af6b80c72b35b30ef6dc3fb)

prepare() {
  mv PySpike-0.9.0 source
  cd source
  python setup.py build_ext --inplace
}

build() {
  cd source
  python -m build --wheel --no-isolation
}

check() {
  cd source
  export MPLBACKEND=Agg OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
  python -m pytest -q test
}

package() {
  cd source
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 License.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
