# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-truncnorm
pkgdesc='Moments of truncated multivariate normal distributions'
pkgver=0.0.2
pkgrel=1
url=https://github.com/jluttine/truncnorm
arch=(any)
license=(MIT)
makedepends=(python-build python-installer python-wheel python-setuptools python-setuptools-scm)
depends=(python python-numpy python-scipy)
source=('python-truncnorm-c9f482caf38501290890a919f6e157dcea171cda.tar.gz::https://github.com/jluttine/truncnorm/archive/c9f482caf38501290890a919f6e157dcea171cda.tar.gz' variance-scale.patch check-numerics.py)
sha256sums=(af993290f24d563bc07c994f69575d5d9f555e8aea93a55989d7fc446ba4bf3c 9ee4dcda9442889d4929d10995d09251836bf1f718455995cb7bb0aa2aa46aa2 6eeff73f8630782b4ea6870451a45df6b339bf7dca319f78719f6627b25f2ea7)

prepare() {
  mv truncnorm-c9f482caf38501290890a919f6e157dcea171cda source
  cp source/truncnorm/truncnorm.py "$srcdir/original-truncnorm.py"
  cd source
  # Correct one-sided covariance scaling and the scalar base case for unbounded moments.
  patch -Np1 -i "$srcdir/variance-scale.patch"
}

build() {
  cd source
  SETUPTOOLS_SCM_PRETEND_VERSION="$pkgver" python -m build --wheel --no-isolation
}

check() {
  python -m venv --system-site-packages --without-pip "$srcdir/check-env"
  "$srcdir/check-env/bin/python" -m installer source/dist/*.whl
  # This release has no upstream test suite. Compare to independent SciPy moments.
  "$srcdir/check-env/bin/python" -I "$srcdir/check-numerics.py" "$srcdir/original-truncnorm.py"
  "$srcdir/check-env/bin/python" -I "$srcdir/check-numerics.py"
}

package() {
  cd source
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
