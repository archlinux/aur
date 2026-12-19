# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=files-to-prompt
pkgver=0.6
pkgrel=1
pkgdesc='Concatenate files into a prompt for language models'
arch=('any')
url='https://github.com/simonw/files-to-prompt'
license=('Apache-2.0')
depends=('python' 'python-click')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz"
        'click-tests.patch')
sha256sums=('30c86c967e216eb100151a4d1facd646ef9b9fad525fb6174a5fdcbb8c0efc58'
            'dbe70440244766dc7cf7cb947c9af21f4045620b0c9473b8fdc7c9f2d365f6a5')

prepare() {
  cd "$pkgname-$pkgver"
  # Click 8.2+ always captures stdout and stderr separately.
  patch -Np1 -i "$srcdir/click-tests.patch"
}

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  python -m venv --system-site-packages --without-pip "$srcdir/check-env"
  "$srcdir/check-env/bin/python" -m installer "$pkgname-$pkgver"/dist/*.whl
  "$srcdir/check-env/bin/python" -I -m pytest --import-mode=importlib -v \
    "$pkgname-$pkgver/tests" --junitxml="$srcdir/pytest-results.xml"
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
