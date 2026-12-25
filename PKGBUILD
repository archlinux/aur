# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=fairlearn
pkgname=python-$_name
pkgver=0.16.0
pkgrel=1
pkgdesc='A Python package to assess and improve fairness of machine learning models.'
arch=('any')
url="https://github.com/fairlearn/$_name"
license=('MIT')
depends=('python'
         'python-narwhals'
         'python-numpy'
         'python-pandas'
         'python-scikit-learn'
         'python-scipy')
makedepends=('python-setuptools'
             'python-build'
             'python-installer')
checkdepends=('python-pytest'
              'python-pytest-cov'
              'python-pytest-mock'
              'python-pytest-mpl'
              'python-matplotlib'
              'python-lightgbm-cpu-only'
              'python-polars'
              'python-pyarrow'
              'git')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('3884bedbdfe37c8523da00c56a65211b80c403a9a0a358e01c1c1e89a7eb917b')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
    --mpl
    --mpl-baseline-path=test/unit/plot_snapshots
    --ignore=test/install
  )
  cd "$_name-$pkgver"
  export MPLBACKEND=Agg
  PYTHONPATH=$PWD pytest "${pytest_options[@]}" test
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
