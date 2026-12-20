# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-flox
pkgver=0.11.2
pkgrel=1
pkgdesc='Fast grouped reductions for NumPy, Dask and xarray'
arch=(any)
url=https://github.com/xarray-contrib/flox
license=(Apache-2.0)
depends=(python 'python-numpy>=1.26' 'python-pandas>=2.1' 'python-numpy-groupies>=0.9.19' python-scipy python-toolz 'python-packaging>=21.3')
# Arch pandas uses system timezone data, but wheel metadata validation also
# requires the Python tzdata distribution while building this consumer.
makedepends=(python-build python-installer python-setuptools python-setuptools-scm python-wheel python-tzdata)
# Keep sparse optional. Its Numba backend does not yet support NumPy 2.6
# and its versioned SciPy dependency conflicts with the MKL provider.
# The same pytest selection exercises sparse cases whenever it is installed.
checkdepends=(python-pytest python-pytest-xdist python-hypothesis python-dask python-xarray python-cftime)
optdepends=('python-dask: distributed array reductions' 'python-xarray: labelled array reductions' 'python-cachey: cache intermediate results'  'python-sparse: sparse array reductions'  'python-matplotlib: visualize group cohorts' 'python-cftime: nonstandard calendars')
source=(python-flox-v0.11.2.tar.gz::https://github.com/xarray-contrib/flox/archive/refs/tags/v0.11.2.tar.gz numpy-mode-scalar.patch)
sha256sums=(384aa087ecb305b591ce53831b562054be25f6e17daad23f23827ed799d364cb 8413a7faa209cf44da814c4732023037aa413bb7f4e97847abe44dc08947d232)

prepare() {
  cd "flox-$pkgver"
  # Preserve numpy-groupies' -1 sentinel for empty groups. NumPy rejects
  # negative flat indices before the normal finalization step.
  python - <<'FIX'
from pathlib import Path
p = Path("flox/core.py")
old = '        results["intermediates"][0] = np.unravel_index(results["intermediates"][0], array.shape)[-1]'
new = '''        index = results["intermediates"][0]
        missing = index == -1
        offsets = np.unravel_index(np.where(missing, 0, index), array.shape)[-1]
        results["intermediates"][0] = np.where(missing, -1, offsets)'''
s = p.read_text()
assert s.count(old) == 1
s = s.replace(old, new)
old = '        newidx = np.unravel_index(results["intermediates"][1], array.shape)'
assert s.count(old) == 1 and s.count(' = idx[newidx]') == 1
s = s.replace(old, """        index = results["intermediates"][1]
        missing = index == -1
        newidx = np.unravel_index(np.where(missing, 0, index), array.shape)""")
p.write_text(s.replace(' = idx[newidx]', ' = np.where(missing, -1, idx[newidx])'))
FIX
  patch -Np1 -i "$srcdir/numpy-mode-scalar.patch"
}
build() {
  cd "flox-$pkgver"
  SETUPTOOLS_SCM_PRETEND_VERSION="$pkgver" python -m build --wheel --no-isolation
}
check() {
  cd "flox-$pkgver"
  # Test the documented missing-backend error when sparse is absent.
  # With sparse installed the original numerical assertions run unchanged.
  sed -i '/^                actual, \*groups = call()$/i\                from importlib.util import find_spec\n                if isinstance(reindex, ReindexStrategy) and find_spec("sparse") is None:\n                    with pytest.raises(ImportError, match="must be installed to reindex"):\n                        call()\n                    continue' tests/test_core.py
  # Core reductions and xarray/Dask integration; optional backend matrices and
  # ASV benchmarks are outside this representative package validation scope.
  export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
  python -m pytest -v -n "${CMAKE_BUILD_PARALLEL_LEVEL:-2}" \
    --junitxml="$srcdir/pytest-results.xml" \
    tests/test_core.py tests/test_xarray.py
}
package() {
  cd "flox-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
