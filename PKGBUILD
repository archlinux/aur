# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-gplearn
pkgver=0.4.3
pkgrel=1
pkgdesc='Genetic programming for symbolic regression, classification and feature engineering'
arch=(any)
url=https://github.com/trevorstephens/gplearn
license=(BSD-3-Clause)
depends=(python 'python-joblib>=1.3' 'python-scikit-learn>=1.8' python-numpy python-scipy)
makedepends=(python-build python-installer python-hatchling)
checkdepends=(python-pytest)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('f9076f105e00c20aee9dc4c18e68ee537309d9c8294b49bbc75caa87fdab7d0f')

prepare() {
  # Run tests from the source tree without shipping pytest as a runtime dependency.
  cat >> "gplearn-$pkgver/pyproject.toml" <<END

[tool.hatch.build.targets.wheel]
exclude = ["/gplearn/tests"]
END
}

build() {
  cd "gplearn-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "gplearn-$pkgver"
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m pytest -v gplearn/tests
}

package() {
  cd "gplearn-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
