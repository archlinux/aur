# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-faster-coco-eval
pkgver=1.8.1
pkgrel=1
pkgdesc="C++ implementation of COCO detection and segmentation metrics"
arch=('x86_64')
url="https://github.com/MiXaiLL76/faster_coco_eval"
license=('Apache-2.0')
depends=(python python-numpy libstdc++ glibc)
makedepends=(python-build python-installer python-wheel python-setuptools cython pybind11 python-numpy)
checkdepends=(python-pytest python-parameterized python-pytest-cov)
_commit=a6b49d9e4d46a28110b05f7cb99f057f28a6d7d2
source=("$pkgname-$_commit.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('a334b50e3892f97beaf5982d437ec21729c3753eba0a11840da098d5692fa8e9')

prepare() {
  cd "faster_coco_eval-$_commit"
  # Compile the COCO evaluator against Arch's pybind11 3.1.
  sed -i 's/pybind11>=2.12.0, <3/pybind11>=2.12.0, <3.2/' pyproject.toml
  sed -i 's/ParallelCompile("4")/ParallelCompile("NTHREADS", default=2)/' setup.py
}

build() {
  cd "faster_coco_eval-a6b49d9e4d46a28110b05f7cb99f057f28a6d7d2"
  python -m build --wheel --no-isolation
}

check() {
  local site="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -m installer --destdir="$srcdir/check" "faster_coco_eval-a6b49d9e4d46a28110b05f7cb99f057f28a6d7d2"/dist/*.whl
  export PYTHONPATH="$site"
  python -P - <<'PY'
import numpy as np
from faster_coco_eval import COCO, COCOeval_faster, mask
image = np.zeros((10, 15), dtype=np.uint8, order='F')
image[1:5, 2:7] = 1
rle = mask.encode(image)
assert mask.area(rle) == 20
np.testing.assert_array_equal(mask.decode(rle), image)
gt = COCO()
gt.dataset = {'images':[{'id':1,'width':15,'height':10}], 'categories':[{'id':1,'name':'object'}], 'annotations':[{'id':1,'image_id':1,'category_id':1,'bbox':[2,1,5,4],'area':20,'iscrowd':0}]}
gt.createIndex()
dt = gt.loadRes([{'image_id':1,'category_id':1,'bbox':[2,1,5,4],'score':0.95}])
evaluation = COCOeval_faster(gt, dt, 'bbox')
evaluation.evaluate()
evaluation.accumulate()
evaluation.summarize()
assert evaluation.stats[0] > 0.99
PY
  cd "faster_coco_eval-$_commit"
  PYTHONSAFEPATH=1 python -P -m pytest --import-mode=importlib tests
}

package() {
  cd "faster_coco_eval-a6b49d9e4d46a28110b05f7cb99f057f28a6d7d2"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
