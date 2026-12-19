# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-pymicro-features
pkgver=2.0.2
pkgrel=1
pkgdesc='Streaming audio features from the TensorFlow Lite Micro frontend'
arch=('x86_64')
url='https://github.com/rhasspy/pymicro-features'
license=('Apache-2.0' 'BSD-3-Clause')
depends=('python' 'glibc')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest' 'python-syrupy')
source=("pymicro-features-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'relative-sources.patch')
sha256sums=('142b3b655907b061340a2057b24efbbd4c600a88808b77bc4d33a213bfc46217'
            'a8386ccf6aab21167e09cf87dbac15f8b6c4e5251419731584718ad9a2015f7a')

prepare() {
  cd "pymicro-features-$pkgver"
  patch -Np1 -i "$srcdir/relative-sources.patch"
}

build() {
  cd "pymicro-features-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  python -m venv --system-site-packages --without-pip "$srcdir/check-env"
  "$srcdir/check-env/bin/python" -m installer "pymicro-features-$pkgver"/dist/*.whl
  "$srcdir/check-env/bin/python" -I -m pytest --import-mode=importlib -v \
    "pymicro-features-$pkgver/tests" --junitxml="$srcdir/pytest-results.xml"
}

package() {
  cd "pymicro-features-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  sed -n '2,/^\*\//{ /^\*\//d; p; }' kissfft/kiss_fft.cc \
    > "$pkgdir/usr/share/licenses/$pkgname/KissFFT-BSD-3-Clause"
}
