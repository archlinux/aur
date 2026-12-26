# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-pytorch-metric-learning
pkgver=3.0.7
pkgrel=1
pkgdesc="Metric learning losses, distances, miners and samplers for PyTorch"
arch=('any')
url="https://github.com/KevinMusgrave/pytorch-metric-learning"
license=('MIT')
# Faiss 1.15 imports packaging.version without declaring it at runtime.
depends=('python' 'python-packaging' 'python-numpy>=2.5.3' 'python-pytorch>=2.14.0')
makedepends=(git python-build python-installer python-wheel python-setuptools)
checkdepends=(python-pytest python-faiss python-pygal python-scikit-learn)
optdepends=('python-faiss: nearest-neighbor retrieval' 'python-scikit-learn: clustering metrics')
# The benchmark tests check Git revisions and cleanliness of the source tree.
_commit=5da174a7aa80c38557fa78b8eb3b16b457281a3e
source=("pytorch-metric-learning-$pkgver::git+$url.git#commit=$_commit")
sha256sums=('SKIP')

prepare() {
  cd pytorch-metric-learning-3.0.7
  # Build with Arch's setuptools 84 patch release.
  sed -i 's/setuptools==84.1.0/setuptools>=84.1.0,<85/' pyproject.toml
}

build() {
  cd pytorch-metric-learning-3.0.7
  python -m build --wheel --no-isolation
}

check() {
  local site="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -m installer --destdir="$srcdir/check" pytorch-metric-learning-3.0.7/dist/*.whl
  export PYTHONPATH="$site"
  python -P - <<'PY'
import faiss,numpy as np
a=np.eye(2,dtype=np.float32)
i=faiss.IndexFlatL2(2)
i.add(a)
d,x=i.search(a,1)
assert x.tolist()==[[0],[1]] and d.sum()==0
import torch
from pytorch_metric_learning import losses
features = torch.tensor([[1.,0.], [0.,1.], [1.,0.1], [0.1,1.]], requires_grad=True)
labels = torch.tensor([0, 0, 1, 1])
loss = losses.TripletMarginLoss(margin=0.2)(features, labels)
assert loss.item() > 0
loss.backward()
assert torch.isfinite(features.grad).all() and features.grad.abs().sum() > 0
PY
  cd pytorch-metric-learning-3.0.7
  TEST_DEVICE=cpu PYTHONPATH="$site:$PWD" python -P -m pytest -o pythonpath= tests
}

package() {
  cd pytorch-metric-learning-3.0.7
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
