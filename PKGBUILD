# Maintainer: Cycatz <24320926+Cycatz@users.noreply.github.com>
pkgname=python-icu4py
_name=icu4py
pkgver=1.2.0
pkgrel=1
pkgdesc="Python bindings to the ICU (International Components for Unicode) library"
arch=(x86_64 aarch64)
url="https://github.com/adamchainz/icu4py"
license=(MIT)
depends=(python icu glibc libgcc libstdc++)
makedepends=(python-build python-installer python-setuptools python-wheel)
# The PyPI sdist for 1.2.0 lacks locale_types.h, so build from the GitHub tag.
source=("$_name-$pkgver.tar.gz::$url/archive/$pkgver.tar.gz")
sha256sums=('47bf67e7e8af945928ddb2cce36acfb4509de7572ffe19d2687a2fe64ed6de35')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
