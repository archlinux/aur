# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-piq
pkgver=0.8.0
pkgrel=1
pkgdesc="Image quality metrics and perceptual losses for PyTorch"
arch=('any')
url="https://github.com/photosynthesis-team/piq"
license=('Apache-2.0')
depends=(python python-pytorch python-torchvision python-numpy python-scipy)
makedepends=(python-build python-installer python-wheel python-setuptools)
checkdepends=(python-pytest python-scikit-image python-pillow python-tensorflow)
_tag=v0.8.0
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('beab5678dc0085cd473a23c57d3503aac3f985b344cc8ec7c21d62beda5ee446')

build() {
  cd "piq-0.8.0"
  python -m build --wheel --no-isolation
}

check() {
  local site="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -m installer --destdir="$srcdir/check" "piq-0.8.0"/dist/*.whl
  export PYTHONPATH="$site"
  python -P - <<'PY'
import piq
import torch
torch.manual_seed(24)
x=torch.rand(2,3,96,96)
y=(x*0.6).requires_grad_()
assert piq.ssim(x,x) > 0.999
assert piq.psnr(x,x)>piq.psnr(x,y)
loss=piq.SSIMLoss()(x,y)
loss.backward()
assert torch.isfinite(y.grad).all() and y.grad.abs().sum()>0
PY
  cd "piq-$pkgver"
  # Recent image readers keep the single GIF frame as an extra axis.
  sed -Ei "s@(imread\('tests/assets/goldhill(_jpeg)?[.]gif'\))@\\1.squeeze()@g" tests/test_*.py
  # Local numerical tests. Learned metrics require external pretrained networks.
  TF_NUM_INTRAOP_THREADS=1 TF_NUM_INTEROP_THREADS=1 PYTHONPATH="$site:$PWD" python -P -m pytest -q tests/test_{dss,fsim,gmsd,haarpsi,iw_ssim,kid,mdsi,ms_ssim,pr,psnr,srsim,ssim,tv,utils,vif,vsi}.py
}

package() {
  cd "piq-0.8.0"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
