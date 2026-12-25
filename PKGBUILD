# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=dogwood-aws
pkgname=python-$_name
pkgver=1.2.0
pkgrel=1
pkgdesc='Python bindings for the Dogwood policy frontend (validate, lower, replay, live authorization).'
arch=('x86_64' 'aarch64')
url='https://github.com/dogwood-policy/dogwood-python'
license=('Apache-2.0')
depends=('python'
         'glibc'
         'libgcc')
makedepends=('python-maturin'
             'python-build'
             'python-installer')
checkdepends=('python-pytest')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('18cf6aabaa9564a65ec62768026b637702d4b77eb78744101e9df990edc38660')

prepare() {
  cd "dogwood-python-$pkgver"
  # Use the maturin version shipped by Arch
  sed -i '/^requires = /s/"maturin[<>=!~][^"]*"/"maturin"/' pyproject.toml
  # Remove the notices file that upstream only generates for its own releases
  sed -i '/^license-files = /s/, "THIRD-PARTY-NOTICES"//' pyproject.toml
}

build() {
  cd "dogwood-python-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "dogwood-python-$pkgver"
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -P -m pytest "${pytest_options[@]}" crates/dogwood-python/tests
}

package() {
  cd "dogwood-python-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
