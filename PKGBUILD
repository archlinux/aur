# Maintainer: a821 at mail de
# Contributor: David Runge <dvzrv@archlinux.org>

_name=assertpy
pkgname=python-assertpy
pkgver=2.37.0
pkgrel=1
pkgdesc="Fully typed fluent assertion library for Python"
arch=(any)
url="https://github.com/assertpy/assertpy"
license=(BSD-3-Clause)
depends=(
  python
)
makedepends=(
  python-build
  python-hatchling
  python-installer
  python-wheel
)
optdepends=(
  python-behave
  python-executing
  python-asttokens
  python-idna
  python-jsonpath-ng
  python-jsonschema
  python-referencing
  python-numpy
  python-pandas
  python-polars
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha512sums=('b44a62b2291ea7fe132cf88f6c05bb668aba425c501198d6952a8044da4e4eba6c920b7cb8bfe73b70968643f2b528fc03b30b6a972039fc0e3883c94cf358b2')
b2sums=('7278fda052438b4101dca9b8aed0de62cc63a52ff5adf4a63937faf3933f448326146808bb9cc8a6c9d16fd86dd996400959fbb08db4eee20b5e8c5352810359')

build() {
  cd $_name-$pkgver
  python -m build --wheel --no-isolation
}

# check() takes way too long to run, and requires disabling too many
# tests to pass, so I run these locally rather to force users to run them.

package() {
  cd $_name-$pkgver
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -vDm 644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -vDm 644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
