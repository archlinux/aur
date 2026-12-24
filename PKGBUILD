# Maintainer: Deon Spengler <deon@spengler.co.za>

pkgname=python-samplerate-ledfx
_name=samplerate_ledfx
pkgver=0.5.1
pkgrel=1
pkgdesc="Monolithic python wrapper for libsamplerate based on pybind11 and NumPy"
url="https://github.com/LedFx/samplerate-ledfx"
arch=('x86_64')
license=('MIT')
depends=('python' 'python-numpy')
makedepends=('cmake' 'git' 'pybind11' 'python-build' 'python-installer' 'python-setuptools')
options=('!debug')
provides=('python-samplerate')
conflicts=('python-samplerate')
source=("https://files.pythonhosted.org/packages/source/s/samplerate-ledfx/$_name-$pkgver.tar.gz")
sha256sums=('c15296c0222993fdd94702d4c56573f7bfa32a8e8e6e585369322cc16af1a43f')

build() {
    cd "$_name-$pkgver"

    python -m build --wheel --no-isolation --skip-dependency-check
}

package() {
    cd "$_name-$pkgver"

    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE.rst "$pkgdir/usr/share/licenses/$pkgname/LICENSE.rst"
}
