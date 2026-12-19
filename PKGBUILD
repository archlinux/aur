# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=libunilog
pkgdesc='Unified logging and structured error library for Vitis AI'
pkgver=5.0.0
pkgrel=1
url=https://github.com/Xilinx/Vitis-AI
arch=(x86_64)
license=(Apache-2.0)
makedepends=(cmake ninja python boost)
depends=(google-glog boost-libs glibc libgcc libstdc++)
source=('libunilog-77cb9e6ad6749de55cf6de8d4959b1cb4b27020e.tar.gz::https://github.com/Xilinx/Vitis-AI/archive/77cb9e6ad6749de55cf6de8d4959b1cb4b27020e.tar.gz')
sha256sums=(dbea6bd955ac7bd9ada3c6bd8ed1f3f27d5229607bc646548273caf926bd5760)

prepare() {
  mv Vitis-AI-77cb9e6ad6749de55cf6de8d4959b1cb4b27020e source
  # The exported Python-module CMake helper must support Python without distutils.
  python - <<'PY'
from pathlib import Path
p=Path('source/src/vai_runtime/unilog/cmake/vai_add_pybind11_module.cmake')
s=p.read_text().replace('from distutils import sysconfig','import sysconfig').replace('sysconfig.get_python_lib()',"sysconfig.get_path('purelib')")
p.write_text(s)
PY
}
build() {
  cmake -S source/src/vai_runtime/unilog -B build -G Ninja -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr -DBUILD_SHARED_LIBS=ON -DBUILD_TEST=ON -DCMAKE_POLICY_VERSION_MINIMUM=3.5
  cmake --build build
}
check() {
  build/test/test_exception.bin > errors.log
  grep -q 'The Error ID is M_ERROR' errors.log
  grep -q 'Please handle it!' errors.log
}
package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 source/src/vai_runtime/unilog/Copyright.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
