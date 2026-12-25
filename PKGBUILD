# Maintainer: SteamedFish <steamedfish@hotmail.com>
# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=skops
pkgname=python-$_name
pkgver=0.16.0
pkgrel=1
pkgdesc='A set of tools, related to machine learning in production.'
arch=('any')
url="https://github.com/skops-dev/$_name"
license=('MIT')
depends=('python'
         'python-numpy'
         'python-scipy'
         'python-scikit-learn'
         'python-prettytable'
         'python-packaging')
makedepends=('python-hatchling'
             'python-hatch-vcs'
             'python-setuptools-scm'
             'python-build'
             'python-installer')
checkdepends=('python-pytest'
              'python-flaky'
              'python-rich'
              'python-matplotlib'
              'python-pandas'
              'python-lightgbm-cpu-only'
              'python-xgboost-cpu-only'
              'python-fairlearn'
              'python-catboost'
              'pandoc-cli')
optdepends=('python-rich: rich')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('6ce9d729bc9ac8be39335e843c091d918b5bd80b18d13924d293c5fd34e9f513')

prepare() {
  cd "$_name-$pkgver"
  # Use the setuptools-scm version shipped by Arch
  sed -i '/^requires = /s/"setuptools-scm[<>=!~][^"]*"/"setuptools-scm"/' pyproject.toml
  # pytest 9.2 deprecates module-scoped fixtures defined as instance methods
  sed -i 's/^    @pytest.fixture(scope="module")$/    @pytest.fixture/' skops/io/tests/test_external.py
}

build() {
  cd "$_name-$pkgver"
  export SETUPTOOLS_SCM_PRETEND_VERSION=$pkgver
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
    --override-ini="addopts="
    --doctest-modules
  )
  cd "$_name-$pkgver"
  PYTHONPATH=$PWD pytest "${pytest_options[@]}" $_name
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
