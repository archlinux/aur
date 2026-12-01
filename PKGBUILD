# Maintainer: Hector <hsearaDOTatDOTgmailDOTcom>
pkgname=openmm
pkgver=8.6.1
pkgrel=1
pkgdesc='Toolkit for molecular simulation using high performance GPU code'
arch=('x86_64')
url='https://openmm.org/'
license=('MIT' 'LGPL-3.0-or-later' 'BSD-3-Clause')
depends=('gcc-libs' 'fftw' 'python' 'python-numpy' 'ocl-icd')
makedepends=('cmake' 'ninja' 'swig' 'doxygen' 'cython' 'python-setuptools'
             'python-wheel' 'python-installer' 'opencl-headers')
optdepends=('opencl-driver: OpenCL device support')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/openmm/openmm/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('SKIP') # Replace with updpkgsums before publication.

# CPU and OpenCL by default; enable CUDA or HIP independently.
# Example: env _cuda=ON makepkg -Csi
: "${_cuda:=OFF}"
: "${_hip:=OFF}"
: "${_opencl:=ON}"
: "${_gpu_tests:=OFF}"

if [[ $_cuda == ON ]]; then
  depends+=('cuda')
fi
if [[ $_hip == ON ]]; then
  depends+=('hip-runtime-amd')
  makedepends+=('rocm-cmake')
fi

prepare() {
  cd "$pkgname-$pkgver"
  # Never let upstream setup.py remove an existing system installation.
  sed -i 's/^        uninstall()$/        pass/' wrappers/python/setup.py
  sed -i 's/^IS_RELEASED = False$/IS_RELEASED = True/' wrappers/python/setup.py
  rm -rf "$srcdir/build" "$srcdir/stage"
}

build() {
  cmake -S "$pkgname-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DPYTHON_EXECUTABLE=/usr/bin/python \
    -DOPENMM_BUILD_PYTHON_WRAPPERS=ON \
    -DOPENMM_GENERATE_API_DOCS=OFF \
    -DOPENMM_BUILD_EXAMPLES=OFF \
    -DOPENMM_BUILD_CUDA_LIB="$_cuda" \
    -DOPENMM_BUILD_HIP_LIB="$_hip" \
    -DOPENMM_BUILD_OPENCL_LIB="$_opencl" \
    -DBUILD_TESTING=ON \
    -DOPENMM_BUILD_CUDA_TESTS="$_gpu_tests" \
    -DOPENMM_BUILD_HIP_TESTS="$_gpu_tests" \
    -DOPENMM_BUILD_OPENCL_TESTS="$_gpu_tests"
  cmake --build build

  # Stage libraries for linking the Python wheel, not into the live system.
  DESTDIR="$srcdir/stage" cmake --install build
  DESTDIR="$srcdir/stage" cmake --build build --target PythonBdistWheel
  test -n "$(find build/python/dist -maxdepth 1 -name '*.whl' -print -quit)"
}

check() {
  cd "$srcdir/build"
  local log="$srcdir/openmm-tests.log"
  local xml="$srcdir/openmm-tests.xml"
  local stochastic="$srcdir/openmm-stochastic-failures.log"
  rm -f "$xml" "$stochastic"

  # One initial attempt and five retries.
  LD_LIBRARY_PATH="$PWD${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}" \
    OPENMM_PLUGIN_DIR="$srcdir/stage/usr/lib/plugins" \
    ctest --output-on-failure --no-tests=error --repeat until-pass:6 \
      --output-junit "$xml" 2>&1 | tee "$log"
  local -a status=("${PIPESTATUS[@]}")
  (( status[1] == 0 )) || return 1
  (( status[0] == 0 )) && return 0
  (( status[0] == 8 )) || return "${status[0]}"

  # Inspect final failures individually, not the combined retry log.
  python - "$xml" "$stochastic" <<'PYTESTLOG'
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

failed = [t for t in ET.parse(sys.argv[1]).iter('testcase')
          if t.get('status') not in ('run', 'notrun')
          or t.find('failure') is not None or t.find('error') is not None]
accepted = []
for t in failed:
    f = t.find('failure')
    output = t.findtext('system-out', '') + '\n' + (f.text or '' if f is not None else '')
    if (t.get('status') == 'fail' and f is not None and t.find('error') is None
            and f.get('message') == 'Failed' and 'Assertion failure' in output
            and 'This test is stochastic and may occasionally fail' in output):
        accepted.append(t.get('name', '') + '\n' + output)
if accepted:
    Path(sys.argv[2]).write_text('\n\n'.join(accepted))
    print(f'WARNING: Stochastic failures recorded in {sys.argv[2]}')
sys.exit(0 if accepted and len(accepted) == len(failed) else 1)
PYTESTLOG
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  python -m installer --destdir="$pkgdir" build/python/dist/*.whl
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  mv "$pkgdir"/usr/licenses/*.txt "$pkgdir/usr/share/licenses/$pkgname/"
  rmdir "$pkgdir/usr/licenses"
}
