# Maintainer: Deon Spengler <deon@spengler.co.za>

pkgname=python-pyfastnoiselite-ledfx
_name=pyfastnoiselite_ledfx
pkgver=0.0.10
pkgrel=1
pkgdesc="Cython wrapper for Auburn's FastNoise Lite noise library (LedFx fork of pyfastnoiselite)"
arch=('x86_64')
url="https://github.com/LedFx/pyfastnoiselite-ledfx"
license=('MIT')
depends=('gcc-libs' 'glibc' 'python' 'python-numpy')
makedepends=('cython' 'python-build' 'python-installer' 'python-setuptools' 'python-setuptools-scm' 'python-wheel')
# Installs the same "pyfastnoiselite" module as the original project
provides=('python-pyfastnoiselite')
conflicts=('python-pyfastnoiselite')
options=('!debug')
source=("https://files.pythonhosted.org/packages/source/p/pyfastnoiselite-ledfx/$_name-$pkgver.tar.gz")
sha256sums=('3b280f4a7b1ba220ba05b14f06b634dd28dbbc18b7633f87827e314ee2cd0426')

build() {
    cd "$_name-$pkgver"

    python -m build --wheel --no-isolation
}

package() {
    cd "$_name-$pkgver"

    python -m installer --destdir="$pkgdir" dist/*.whl

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 ext/FastNoise/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE.FastNoiseLite"
}
