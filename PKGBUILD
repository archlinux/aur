# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-fastspec
pkgver=0.2.21
pkgrel=1
pkgdesc="Generate Python API clients from OpenAPI and GraphQL specifications"
arch=(any)
url="https://github.com/AnswerDotAI/fastspec"
license=(Apache-2.0)
depends=(python 'python-fastcore>=2.3.33' 'python-fasttransport>=0.0.9')
makedepends=(python-build python-installer python-setuptools python-wheel)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('6b180210483ec224859d4ad69b41d4617cb615feedb4039f7cf988a99e5d510a')

build() {
  cd "fastspec-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "fastspec-$pkgver"
  python -m installer --destdir="$srcdir/check" dist/*.whl
  export PYTHONPATH="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -P - <<'PY'
from fastspec.oapi import _path, _join_url
path = _path('/items/{id}', {'id':'one two'})
assert _join_url('https://example.org/', path) == 'https://example.org/items/one%20two'
PY
}

package() {
  cd "fastspec-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
