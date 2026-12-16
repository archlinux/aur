# Maintainer: Smoolak <smoolak@gmail.com>
# Contributor: redponike <proton (dot) me>
# Contributor: Fabio Zanini <fabio.zanini _at_ fastmail.fm>

pkgname=python-scikit-bio
pkgver=0.7.4
pkgrel=1
pkgdesc="Python data structures and algorithms for bioinformatics"
arch=('x86_64')
url="https://scikit.bio"
license=('BSD-3-Clause')
depends=(
  'python'
  'python-array-api-compat>=1.3'
  'python-biom-format>=2.1.16'
  'python-decorator>=3.4.2'
  'python-h5py>=3.6.0'
  'python-numpy>=2'
  'python-pandas>=1.5.0'
  'python-patsy>=0.5.0'
  'python-requests>=2.20.0'
  # The source-built SciPy MKL variants provide an unversioned capability.
  'python-scipy'
  'python-statsmodels>=0.14.0'
)
makedepends=('cython' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-coverage' 'python-matplotlib' 'python-packaging' 'python-pytest' 'python-responses')
optdepends=(
  'python-matplotlib: plotting and installed test suite'
  'python-pytest: installed test suite'
  'python-responses: HTTP mocks for the installed test suite'
)
source=("$pkgname-$pkgver.tar.gz::https://github.com/scikit-bio/scikit-bio/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('a7445cba68cfc9ac48ab01cfaa5c1104b4c320480190ec229b5738419770af03')

build() {
  cd "scikit-bio-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  local test_root
  test_root=$(mktemp -d "$srcdir/check.XXXXXX")
  python -m installer --destdir="$test_root" "scikit-bio-$pkgver"/dist/*.whl
  export PYTHONPATH="$test_root$(python -c 'import site; print(site.getsitepackages()[0])')"
  cd "$test_root"
  python - <<'PYTESTPROVIDERS'
from importlib.metadata import version
from packaging.version import Version

assert Version(version('numpy')) >= Version('2.0')
assert Version(version('scipy')) >= Version('1.9.0')
PYTESTPROVIDERS
  PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m skbio.test \
    -c "$srcdir/scikit-bio-$pkgver/pyproject.toml"
}

package() {
  cd "scikit-bio-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
