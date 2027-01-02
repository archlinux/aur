# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-ghapi
pkgver=2.1.18
pkgrel=1
pkgdesc="Python client for the GitHub API"
arch=(any)
url="https://github.com/fastai/ghapi"
license=(Apache-2.0)
depends=(python 'python-fastcore>=2.2.23' 'python-fastspec>=0.2.21' 'python-fasttransport>=0.0.9')
makedepends=(python-build python-installer python-setuptools python-wheel)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('1afe185e061431636869bd0eee4520dd48855661a591f92639ec131e39c82f15')

build() {
  cd "ghapi-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "ghapi-$pkgver"
  python -m installer --destdir="$srcdir/check" dist/*.whl
  export PYTHONPATH="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -P - <<'PY'
from ghapi.core import GhApi
api = GhApi(owner='example', repo='sample', authenticate=False)
assert callable(api.repos.get) and callable(api.issues.list_for_repo)
PY
}

package() {
  cd "ghapi-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
