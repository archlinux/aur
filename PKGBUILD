# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-pyclustering
pkgdesc='Clustering algorithms with a native C++ computational core'
pkgver=0.10.1.2
pkgrel=1
url=https://github.com/annoviko/pyclustering
arch=(x86_64)
license=(BSD-3-Clause)
makedepends=(cmake ninja python-build python-installer python-wheel python-setuptools)
depends=(python python-numpy python-scipy python-matplotlib python-pillow libgcc libstdc++ glibc)
source=('python-pyclustering-5b80a676a2918dbf4b8efc600520332be058aaec.tar.gz::https://github.com/annoviko/pyclustering/archive/5b80a676a2918dbf4b8efc600520332be058aaec.tar.gz')
sha256sums=(5fc02a59be3458f21a90c1cd3a762762f510c8bc755805a70bbae7276bbb382b)

prepare() {
  mv pyclustering-5b80a676a2918dbf4b8efc600520332be058aaec source
  cd source
  # Rebuild the native core; do not ship the upstream Windows/macOS/Linux binaries.
  find pyclustering/core -type f \( -name '*.so' -o -name '*.dll' \) -delete
  python - <<'PY'
from pathlib import Path
import re
p=Path('setup.py');s=p.read_text()
s=s.replace('from setuptools.command.test import test as command','')
s=re.sub(r'class setup_tests_runner\(command\):.*?(?=\nsetup\()', '',s,flags=re.S)
s=s.replace("cmdclass={'test': setup_tests_runner}", 'cmdclass={}')
# Documentation belongs under /usr/share, not directly in /usr.
s=s.replace("data_files=[('', ['LICENSE', 'CHANGES', 'README.rst', 'PKG-INFO.rst'])]",'data_files=[]')
p.write_text(s)
# Upstream declares two shared targets with the same output path. Keep the
# target that copies the rebuilt core into the Python package.
p=Path('ccore/src/CMakeLists.txt');s=p.read_text()
for line in ['add_library(pyclustering SHARED ${PYCLUSTERING_SOURCES})',
             'target_compile_definitions(pyclustering PUBLIC EXPORT_PYCLUSTERING_INTERFACE)',
             'target_link_libraries(pyclustering Threads::Threads)']:
    assert line in s
    s=s.replace(line,'')
p.write_text(s)
# GCC 16 no longer supplies these standard declarations through unrelated headers.
for p in Path('ccore').rglob('*'):
    if p.suffix not in ['.cpp','.h','.hpp']:continue
    s=p.read_text()
    if 'std::numeric_limits' in s and not re.search(r'#include\s*[<"]limits[>"]',s):
        p.write_text('#include <limits>\n'+s)
PY
}

build() {
  cmake -S source/ccore -B build -G Ninja -DCMAKE_BUILD_TYPE=None
  cmake --build build --target pyclustering-shared utcore
  cd source
  python -m build --wheel --no-isolation
}

check() {
  # Upstream sample paths are relative to ccore/build, two levels below source.
  (cd source/ccore/build && ./utcore --gtest_output="xml:$srcdir/ccore-results.xml")
  python -m venv --system-site-packages --without-pip "$srcdir/check-env"
  "$srcdir/check-env/bin/python" -m installer source/dist/*.whl
  cd "$srcdir"
  MPLBACKEND=Agg "$srcdir/check-env/bin/python" -I -m unittest -v \
    pyclustering.cluster.tests.unit.ut_kmeans pyclustering.cluster.tests.unit.ut_dbscan \
    pyclustering.cluster.tests.integration.it_kmeans pyclustering.cluster.tests.integration.it_dbscan
}

package() {
  cd source
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.rst "$pkgdir/usr/share/doc/$pkgname/README.rst"
}
