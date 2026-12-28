# Maintainer: Marten Hoffmann <maa@mailbox.org>
# Contributor: Anton Kudelin <kudelin at proton dot me>
# Contributor: Butui Hu <hot123tea123@gmail.com>

_pyname=fastprogress
pkgname=python-$_pyname
pkgver=1.1.10
pkgrel=1
pkgdesc='Simple and flexible progress bar for Jupyter Notebook and console'
arch=(any)
url='https://github.com/fastai/fastprogress'
license=(Apache-2.0)
depends=(ipython python-matplotlib python-fastcore)
makedepends=(python-setuptools python-build python-installer python-wheel)
source=($pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz)
sha256sums=('12acd9b3864c2cc8e13d2259450921cf6349f9ca28fc8a2a1d595f8ee0e6b88f')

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
