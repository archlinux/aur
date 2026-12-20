# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-pyswarms
pkgver=1.3.0
pkgrel=1
pkgdesc='Particle swarm optimization toolkit'
arch=(any)
url=https://github.com/ljvmiranda921/pyswarms
license=(MIT)
depends=(python python-numpy python-scipy python-matplotlib python-attrs python-tqdm python-yaml)
makedepends=(python-build python-installer python-wheel python-setuptools)
checkdepends=(python-pytest)
source=('python-pyswarms-1.3.0.tar.gz::https://github.com/ljvmiranda921/pyswarms/archive/refs/tags/v.1.3.0.tar.gz')
sha256sums=(8ae477f52cdfbd0b0a5be86bc0c1d93b3d46d7d5359e8730373896f506667739)

prepare() {
  mv pyswarms-v.1.3.0 source
  # Extend the upstream exclusion to subpackages under the generic tests namespace.
  sed -i 's/"docs", "tests"/"docs", "tests", "tests.*"/' source/setup.py
  sed -i 's/from matplotlib.axes._subplots import SubplotBase/from matplotlib.axes import SubplotBase/' source/tests/utils/plotters/test_plotters.py
  # Delaunay and random neighborhoods have unequal lengths. Keep each index vector intact.
  sed -i '/self.neighbor_idx = np.array($/s/np.array(/list(/' source/pyswarms/backend/topology/{pyramid,random}.py
  # Python 3 range replaces the only use of the Python 2 compatibility module.
  sed -i '/^future$/d' source/requirements.in
  find source/pyswarms -name '*.py' -exec sed -i 's/^from past.builtins import xrange$/xrange = range/' {} +
}

build() {
  cd source
  python -m build --wheel --no-isolation
}

check() {
  cd source
  export MPLBACKEND=Agg OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
  # Upstream tests size their worker pool using multiprocessing.cpu_count().
  PYTHON_CPU_COUNT=2 python -m pytest -vv --tb=short tests
}

package() {
  cd source
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
