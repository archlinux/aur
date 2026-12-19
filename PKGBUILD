# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-csaps
pkgver=1.3.3
pkgrel=1
pkgdesc='Cubic smoothing splines for multidimensional data'
arch=(any)
url=https://github.com/espdev/csaps
license=(MIT)
depends=(python python-numpy python-scipy python-typing_extensions)
makedepends=(python-build python-installer python-wheel python-setuptools python-poetry-core)
checkdepends=(python-pytest)
source=('python-csaps-1.3.3.tar.gz::https://github.com/espdev/csaps/archive/refs/tags/v1.3.3.tar.gz')
sha256sums=(9c1b921445b4c4087e6680843ee09257cb87279ebd8bd506ccde5ace471761ec)

prepare() {
  mv csaps-1.3.3 source
}

build() {
  cd source
  python -m build --wheel --no-isolation
}

check() {
  cd source
  export MPLBACKEND=Agg OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
  python -m pytest -q tests
}

package() {
  cd source
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
