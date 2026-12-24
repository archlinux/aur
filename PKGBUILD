# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-yuvio
pkgver=1.6
pkgrel=1
pkgdesc="Read and write uncompressed YUV frames and videos"
arch=('any')
url="https://github.com/labradon/yuvio"
license=('MIT')
depends=(python python-numpy python-psutil)
makedepends=(python-build python-installer python-wheel python-setuptools)
_tag=v1.6
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('a18fc432c2d9dfb431a4150a57282617cfb0caafdcd515de38a1438b7f95323c')

build() {
  cd "yuvio-1.6"
  python -m build --wheel --no-isolation
}

check() {
  local site="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -m installer --destdir="$srcdir/check" "yuvio-1.6"/dist/*.whl
  export PYTHONPATH="$site"
  python -P - <<'PY'
import io
import yuvio
raw = bytes(range(96))
frame = yuvio.imread(io.BytesIO(raw), 8, 8, 'yuv420p')
assert frame.y.shape == (8, 8)
target = io.BytesIO()
yuvio.imwrite(target, frame)
assert target.getvalue() == raw
PY
}

package() {
  cd "yuvio-1.6"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
