# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-fasttransport
pkgver=0.0.12
pkgrel=1
pkgdesc="Synchronous and asynchronous HTTP transports with retry and streaming support"
arch=(any)
url="https://github.com/AnswerDotAI/fasttransport"
license=(Apache-2.0)
depends=(python 'python-fastcore>=2.3.37' 'python-httpx2>=2.9.1')
makedepends=(python-build python-installer python-setuptools python-wheel)
checkdepends=(python-pytest)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('3c30a34f5572d934a71203e94e41ca0e66c4b6e1bd2e0b06a5ed21cc249b09e6')

build() {
  cd "fasttransport-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "fasttransport-$pkgver"
  python -m installer --destdir="$srcdir/check" dist/*.whl
  export PYTHONPATH="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -P - <<'PY'
import httpx2
from fasttransport.core import SyncTransport
def reply(req):
    return httpx2.Response(200, json={'path':req.url.path})
transport = SyncTransport(client=httpx2.AsyncClient(transport=httpx2.MockTransport(reply)))
assert transport.request('GET', 'https://example.org/items') == {'path':'/items'}
PY
  python -P -m pytest -q tests
}

package() {
  cd "fasttransport-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
