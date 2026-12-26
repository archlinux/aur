# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-toppra
pkgver=0.6.11
pkgrel=1
pkgdesc="Time-optimal trajectory parametrization for robot motion"
arch=('x86_64')
url="https://github.com/hungpham2511/toppra"
license=('MIT')
depends=(python python-numpy python-scipy python-matplotlib glibc)
makedepends=(python-build python-installer python-wheel python-setuptools cython)
checkdepends=(python-pytest python-qpoases python-cvxopt python-cvxpy python-msgpack python-pandas python-tabulate python-yaml python-ecos)
optdepends=('python-cvxpy: convex programming solver' 'python-ecos: conic solver' 'python-qpoases: active-set quadratic programming solver')
_tag=0.6.11
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('392a5bb97d08fc9d7e2289e101fa7afccb7ee57b56a307fcc8946d6dda28f088')

build() {
  cd "toppra-0.6.11/python"
  python -m build --wheel --no-isolation
}

check() {
  local site="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -m installer --destdir="$srcdir/check" "toppra-0.6.11/python"/dist/*.whl
  export PYTHONPATH="$site"
  python -P - <<'PY'
import numpy as np
import toppra as ta
from toppra.algorithm import TOPPRA
from toppra.constraint import JointAccelerationConstraint, JointVelocityConstraint
path=ta.SplineInterpolator([0.,1.],np.array([[0.,0.],[1.,0.5]]))
bounds=[JointVelocityConstraint(np.array([1.,1.])),JointAccelerationConstraint(np.array([2.,2.]))]
traj=TOPPRA(bounds,path,solver_wrapper='seidel').compute_trajectory(0.,0.)
assert traj.duration>=1.
np.testing.assert_allclose(traj(traj.duration), [1.,.5],atol=1e-5)
PY
  cd "toppra-$pkgver"
  MPLBACKEND=Agg PYTHONPATH="$site:$PWD/tests" python -P -m pytest -q tests/tests
}

package() {
  cd "toppra-0.6.11/python"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 ../LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
