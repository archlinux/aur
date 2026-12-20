# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-sigima
pkgver=1.4.2
pkgrel=1
pkgdesc='Scientific signal and image processing pipelines'
arch=(any)
url=https://github.com/DataLab-Platform/Sigima
license=(BSD-3-Clause)
# The shipped validation API imports pytest and the bundled test suite.
# scipy-mkl provides unversioned scipy. The wheel retains the upstream bounds.
depends=(python python-pytest python-jsonschema python-guidata "python-numpy<2.6.0" python-scipy "python-scikit-image<0.27" python-tifffile python-imagecodecs python-pandas python-pywavelets python-packaging python-makefun)
# Guidata also needs setuptools to build its public source distribution.
makedepends=(python-setuptools python-build python-installer python-wheel)
checkdepends=(python-pyqt6)
source=('python-sigima-1.4.2.tar.gz::https://github.com/DataLab-Platform/Sigima/archive/refs/tags/v1.4.2.tar.gz')
sha256sums=(d5d6c529ed5a526a7d955f793bfcb5923470b77d169d889bb7cf76d72c65cc0d)

prepare() {
  mv Sigima-1.4.2 source
}

build() {
  cd source
  python -m build --wheel --no-isolation
}

check() {
  cd source
  export QT_QPA_PLATFORM=offscreen
  export MPLBACKEND=Agg OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
  python -m pytest -q --import-mode=importlib
}

package() {
  cd source
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
