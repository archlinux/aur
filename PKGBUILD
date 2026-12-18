# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-ultralytics-thop
pkgver=2.2.6
pkgrel=1
pkgdesc='Count PyTorch model operations and parameters'
arch=('any')
url='https://github.com/ultralytics/thop'
license=('AGPL-3.0-only')
depends=('python' 'python-numpy' 'python-pytorch')
makedepends=('python-build' 'python-installer' 'python-setuptools>=70' 'python-wheel')
conflicts=('python-thop' 'python-pytorch-thop-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('573633d3af15d8dbc2ff90cd774d6e91b8cea0b7b97b1a67ce1313c043319578')

build() {
  cd "thop-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "thop-$pkgver"
  python -m installer --destdir="$srcdir/test-install" dist/*.whl
  local site_packages
  site_packages=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
  PYTHONPATH="$srcdir/test-install$site_packages" python -P - <<'PYWORK'
from importlib.metadata import version
from thop import profile
from torch import nn, zeros

assert version("ultralytics-thop") == "2.2.6"
macs, parameters = profile(nn.Sequential(nn.Linear(4, 3)), inputs=(zeros(1, 4),), verbose=False)
assert (macs, parameters) == (12, 15)
PYWORK
}

package() {
  cd "thop-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
