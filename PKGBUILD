# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=rfc3161-client
pkgname=python-$_name
pkgver=1.0.9
pkgrel=1
pkgdesc='A Python client for the Time-Stamp Protocol (RFC 3161).'
arch=('x86_64' 'aarch64')
url="https://github.com/trailofbits/$_name"
license=('Apache-2.0')
depends=('python'
         'python-cryptography'
         'glibc'
         'libgcc'
         'openssl')
makedepends=('python-maturin'
             'python-build'
             'python-installer')
checkdepends=('python-pytest'
              'python-pretend')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('91dcbf65bc1c9053a857f804cf8b5f1d69e80b0ec11ab37d2364e87b6ef85fa5')

prepare() {
  cd "$_name-$pkgver"
  # Use the maturin version shipped by Arch
  sed -i '/^requires = /s/"maturin *[<>=!~][^"]*"/"maturin"/' pyproject.toml
}

build() {
  cd "$_name-$pkgver"
  export OPENSSL_NO_VENDOR=1
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "$_name-$pkgver"
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -P -m pytest "${pytest_options[@]}" test
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
