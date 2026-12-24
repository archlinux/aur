# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-torch-linear-assignment
pkgver=0.1.0
pkgrel=1
pkgdesc="Batched linear assignment for PyTorch using SciPy and Triton"
arch=('any')
url="https://github.com/ivan-chai/torch-linear-assignment"
license=('Apache-2.0')
depends=(python python-pytorch python-scipy python-triton)
makedepends=(python-build python-installer python-wheel python-setuptools)
checkdepends=(python-pytest python-tqdm python-pandas)
_tag=0.1.0
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('e4a4806cdc091e9f9fee8651206e5dafad815990402b0f0d0ef80e7ea4fdaa42')

build() {
  cd "torch-linear-assignment-0.1.0"
  python -m build --wheel --no-isolation
}

check() {
  local site="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -m installer --destdir="$srcdir/check" "torch-linear-assignment-0.1.0"/dist/*.whl
  export PYTHONPATH="$site"
  python -P - <<'PY'
import torch
from torch_linear_assignment import batch_linear_assignment
cost = torch.tensor([[[5.,1.],[1.,5.]],[[2.,6.],[9.,1.]]])
result = batch_linear_assignment(cost)
assert result.tolist() == [[1,0],[0,1]], result
PY
  cd "torch-linear-assignment-$pkgver"
  python -P -m pytest --import-mode=importlib tests
}

package() {
  cd "torch-linear-assignment-0.1.0"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
