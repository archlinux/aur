# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-qpoases
pkgver=3.2.2
pkgrel=1
pkgdesc="Python bindings for the qpOASES quadratic programming solver"
arch=('x86_64')
url="https://github.com/coin-or/qpOASES"
license=('LGPL-2.1-or-later')
depends=(python python-numpy glibc libstdc++)
makedepends=(cmake python-build python-installer python-wheel cython python-setuptools)
checkdepends=(python-pytest)
_tag=releases/3.2.2
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('e36d795a17b067ea333793d96f17a14fb2bfbd92a4ab86c7f6f513cd9e3e640d')

prepare() {
  cd "qpOASES-releases-$pkgver/interfaces/python"
  # Build the matching long-integer ABI privately into the extension.
  # The public C++ archive uses 32-bit indices and lacks the required ABI.
  sed -i 's/^        cpdef np.ndarray /        cdef np.ndarray /' qpoases.pyx
  sed -i "/runtime_library_dirs/s/= .*/= []/" setup.py
  sed -i 's/% maxViol)/% maxViol.item())/g; s/qpoases_path, "bin"/qpoases_path, "build-arch", "bin"/' tests/test_examples.py
  sed -Ei 's/^( +)print (.*)$/\1print(\2)/' tests/test_examples.py
  sed -i -e 's/"qpoases.pyx", "qpoases.pxd"/"qpoases.pyx"/' \
    -e "s/name='qpOASES interface',/name='qpoases', version='$pkgver',/" \
    -e "s/extra_params\['libraries'\] = .*/extra_params['extra_objects'] = [os.path.join(BASEDIR, 'build-arch', 'libs', 'libqpOASES.a')]/" \
    -e 's/cythonize(ext_modules)/cythonize(ext_modules, language_level=2)/' setup.py
}

build() {
  local src="qpOASES-releases-$pkgver"
  cmake -S "$src" -B "$src/build-arch" -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
    -DQPOASES_BUILD_EXAMPLES=ON -DCMAKE_POSITION_INDEPENDENT_CODE=ON \
    -DCMAKE_CXX_FLAGS="$CXXFLAGS -D__USE_LONG_INTEGERS__ -D__USE_LONG_FINTS__"
  cmake --build "$src/build-arch"
  cd "qpOASES-releases-3.2.2/interfaces/python"
  python -m build --wheel --no-isolation
}

check() {
  local site="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -m installer --destdir="$srcdir/check" "qpOASES-releases-3.2.2/interfaces/python"/dist/*.whl
  export PYTHONPATH="$site"
  python -P - <<'PY'
import numpy as np
from qpoases import PyQProblemB
q=PyQProblemB(2)
status=q.init(np.eye(2),np.array([-2.,1.]),np.zeros(2),np.ones(2),np.array([25],dtype=np.intc))
assert status==0
x=np.empty(2)
q.getPrimalSolution(x)
np.testing.assert_allclose(x,[1.,0.],atol=1e-6)
PY
  python -P -m pytest -q "qpOASES-releases-$pkgver/interfaces/python/tests"
}

package() {
  cd "qpOASES-releases-3.2.2/interfaces/python"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
