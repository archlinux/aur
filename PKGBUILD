# Maintainer: Will Handley <wh260@cam.ac.uk>
pkgname=python-cdifflib
_pyname=cdifflib
pkgver=2.0.0
pkgrel=1
pkgdesc='C-extension drop-in replacement for stdlib difflib (faster diff)'
arch=('x86_64')
url='https://github.com/mduggan/cdifflib'
license=('BSD-3-Clause')
depends=('python' 'glibc')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
checkdepends=('python-pytest')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('f0628d6408a0b0a619bec6ad80dbd67e0d7098cd7303ec902efd0d890ee42f05')

build() {
    cd "$_pyname-$pkgver"
    python -m build --wheel --no-isolation --skip-dependency-check
}

check() {
    cd "$_pyname-$pkgver"
    python -m installer --destdir="$PWD/test-site" dist/*.whl
    local _platlib=$(python -c 'import sysconfig; print(sysconfig.get_path("platlib"))')
    PYTHONPATH="$PWD/test-site$_platlib" python -P -m pytest tests/cdifflib_tests.py
}

package() {
    cd "$_pyname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
