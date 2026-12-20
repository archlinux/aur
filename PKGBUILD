# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-h5sparse
pkgver=0.1.0
pkgrel=1
pkgdesc='Store SciPy sparse matrices in HDF5 files'
arch=(any)
url=https://github.com/appier/h5sparse
license=(MIT)
depends=(python python-h5py python-numpy python-scipy python-six)
makedepends=(python-build python-installer python-wheel python-setuptools)
checkdepends=(python-pytest)
source=('python-h5sparse-0.1.0.tar.gz::https://github.com/appier/h5sparse/archive/refs/tags/0.1.0.tar.gz')
sha256sums=(cf6f578187ac42a24e542f34cc99863f187af747309ca186b522b41dc8fe8880)

prepare() {
  mv h5sparse-0.1.0 source
  # Replace removed pkg_resources and make the test file mode explicit for h5py 3.
  sed -i '/^import pkg_resources/d; s/^__version__.*/__version__ = "0.1.0"/' source/h5sparse/__init__.py
  sed -Ei 's/h5sparse.File\(([a-z0-9_]+)\)/h5sparse.File(\1, "a")/g' source/h5sparse/tests.py
  # h5py 3 cannot append to an empty non-HDF5 file created by mkstemp.
  sed -i '/ = mkstemp/a\    with h5sparse.File(TEMP, "w"): pass' source/h5sparse/tests.py
  python - <<'FIX'
from pathlib import Path
p = Path('source/h5sparse/tests.py')
lines = p.read_text().splitlines()
for i, line in enumerate(lines):
    if 'File(TEMP,' in line:
        lines[i] = line.replace('TEMP', lines[i-1].split()[0])
p.write_text('\n'.join(lines)+'\n')
FIX
  # The test suite runs under pytest without the obsolete nose collector.
  sed -i '/setup_requires=setup_requires,/d' source/setup.py
}

build() {
  cd source
  python -m build --wheel --no-isolation
}

check() {
  cd source
  export MPLBACKEND=Agg OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
  python -m pytest -q h5sparse/tests.py
}

package() {
  cd source
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
