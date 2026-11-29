# Maintainer: Marten Hoffmann <maa@mailbox.org>
# Contributor: Anton Kudelin <kudelin at proton dot me>
# Contributor: Butui Hu <hot123tea123@gmail.com>

_pyname=fastprogress
pkgname=python-$_pyname
pkgver=1.1.6
pkgrel=1
pkgdesc='Simple and flexible progress bar for Jupyter Notebook and console'
arch=(any)
url='https://github.com/fastai/fastprogress'
license=(Apache-2.0)
depends=(ipython python-matplotlib)
mmakedepends=(python-setuptools python-build python-installer python-wheel)
source=($pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz)
sha256sums=('0e255500537f5b5c2ce644c3bbe7a7da55819a3ec9ac9f6258adc68c8ced8e16')

build() {
  cd "$srcdir/$_pyname-$pkgver"
  python -m build \
    --wheel \
    --no-isolation \
    --skip-dependency-check
}

package() {
  cd "$srcdir/$_pyname-$pkgver"
  python -m installer \
    --destdir="$pkgdir" \
    --compile-bytecode=2 \
    dist/*.whl
}
