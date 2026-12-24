# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-mct-quantizers
pkgver=1.7.0
pkgrel=1
pkgdesc="Quantizers for neural network compression with PyTorch and Keras"
arch=('any')
url="https://github.com/sony/mct_quantizers"
license=('Apache-2.0')
depends=(python python-numpy python-packaging)
makedepends=(python-build python-installer python-wheel python-setuptools)
checkdepends=(python-pytest python-pytorch)
optdepends=('python-pytorch: PyTorch quantizers' 'python-tensorflow: TensorFlow quantizers')
_tag=v1.7.0
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('8d57c84f3a4deb49426b0e0f3e97600ea1cff38527222e5dcc30ce0f4d250e42')

build() {
  cd "mct-quantization-layers-1.7.0"
  python -m build --wheel --no-isolation
}

check() {
  local site="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -m installer --destdir="$srcdir/check" "mct-quantization-layers-1.7.0"/dist/*.whl
  export PYTHONPATH="$site"
  python -P - <<'PY'
from mct_quantizers.common.quant_utils import int_quantization_with_threshold
import numpy as np
values = np.array([-2.,-0.5,0.,0.5,2.])
for signed, expected in [(True,[-8,-4,0,4,7]),(False,[0,0,0,8,15])]:
    quantized = int_quantization_with_threshold(values,4,signed,np.array([1.]),0.)
    np.testing.assert_array_equal(quantized,expected)
PY
  cd "mct-quantization-layers-$pkgver"
  python -P -m pytest --import-mode=importlib tests/pytorch_tests/quantizers_tests
}

package() {
  cd "mct-quantization-layers-1.7.0"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
