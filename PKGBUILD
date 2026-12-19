# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-pymicro-vad
pkgver=2.1.0
pkgrel=1
pkgdesc='Small streaming voice activity detector for Python'
arch=('x86_64')
url='https://github.com/rhasspy/pymicro-vad'
license=('Apache-2.0' 'BSD-3-Clause')
depends=('python' 'glibc' 'libgcc' 'libstdc++')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest')
source=("pymicro-vad-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'arch-build-flags.patch')
sha256sums=('5e394c9447276a7fe771da9b772e435004655ed802a357bdefb05282b90949ef'
            'b8e7660d30e19d821e2d68ff18df9ed12ad2a6a7b09836b6ac4c5554ec54f7d0')

prepare() {
  cd "pymicro-vad-$pkgver"
  # Use relative extension sources and preserve makepkg's compiler/strip flags.
  patch -Np1 -i "$srcdir/arch-build-flags.patch"
}

build() {
  cd "pymicro-vad-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  python -m venv --system-site-packages --without-pip "$srcdir/check-env"
  "$srcdir/check-env/bin/python" -m installer "pymicro-vad-$pkgver"/dist/*.whl
  # Import the installed wheel, never the source tree.
  "$srcdir/check-env/bin/python" -I -m pytest --import-mode=importlib -v \
    "pymicro-vad-$pkgver/tests" --junitxml="$srcdir/pytest-results.xml"
}

package() {
  cd "pymicro-vad-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  sed -n '2,/^\*\//{ /^\*\//d; p; }' micro_vad/kissfft/kiss_fft.cc \
    > "$pkgdir/usr/share/licenses/$pkgname/KissFFT-BSD-3-Clause"
}
