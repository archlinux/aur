# Maintainer: Daniel Bershatsky <bepshatsky@yandex.ru>

pkgname=python-grain
_pkgname=${pkgname#python-}
pkgver=0.2.19
pkgrel=1
pkgdesc='A library for loading and transforming data for ML training'
arch=('x86_64')
url='https://github.com/google/grain'
license=('Apache-2.0')
groups=('jax-ml')
depends=(
    'python-absl'
    'python-array-record'
    'python-cloudpickle'
    'python-etils'
    'python-fsspec'  # etils[epath]
    'python-numpy'
    'python-protobuf'
    'python-portpicker'
    'python-typing_extensions'  # etils[epy]
)
makedepends=(
    'pybind11'
    'python-build'
    'python-grpcio-tools'
    'python-installer'
    'python-setuptools'
    'python-wheel'
)
optdepends=()
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'exclude-tests-and-sources.patch')
sha256sums=('4b73e4b65c74593f5fb0aaf97498f2ec0bdcfecfe099f66ad2a0bf3defd504ac'
            '62d3700c0ff97f2c063eb85fe22182ca400ed92431079cda584cb7f0a84b11c9')

prepare() {
    cd "$_pkgname-$pkgver"
    patch -Np1 -i "$srcdir/exclude-tests-and-sources.patch"
}

build() {
    python -m build -nw "$_pkgname-$pkgver"
}

check() {
    cd "$_pkgname-$pkgver/dist"
    python -m zipfile -e *.whl wheel
    PYTHONPATH="$PWD/wheel" python -c 'import grain'
}

package() {
    cd "$_pkgname-$pkgver"
    install -Dm 644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    python -m installer --compile-bytecode 1 --destdir "$pkgdir" \
        dist/"$_pkgname-$pkgver"-*-*.whl
}
