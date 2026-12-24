# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-vmaf-torch
pkgver=1.1.0
pkgrel=1
pkgdesc="Video quality assessment using VMAF in PyTorch"
arch=('any')
url="https://github.com/alvitrioliks/VMAF-torch"
license=('BSD-3-Clause')
depends=(python python-numpy python-pandas python-pytorch python-yuvio)
makedepends=(python-build python-installer python-wheel python-setuptools)
_commit=a14135ec6b35912990e1c834d8998bd5d2e234c3
source=("$pkgname-$_commit.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('b77ae7f9dddeaf846283a07311b9fb2b12f5064c97aa6324ddda1d89827e25b1')

build() {
  cd "VMAF-torch-a14135ec6b35912990e1c834d8998bd5d2e234c3"
  python -m build --wheel --no-isolation
}

check() {
  local site="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -m installer --destdir="$srcdir/check" "VMAF-torch-a14135ec6b35912990e1c834d8998bd5d2e234c3"/dist/*.whl
  export PYTHONPATH="$site"
  python -P - <<'PY'
from vmaf_torch.vmaf import VMAF
import torch
torch.manual_seed(10)
ref=torch.rand((3,1,256,256))*255
metric=VMAF()
with torch.no_grad():
    same=metric(ref,ref)
    noisy=metric(ref,255-ref)
assert torch.isfinite(same).all() and torch.isfinite(noisy).all()
assert same.mean()>noisy.mean(),(same,noisy)
PY
}

package() {
  cd "VMAF-torch-a14135ec6b35912990e1c834d8998bd5d2e234c3"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
