# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=xir
pkgdesc='Vitis AI intermediate representation library, graph tools and Python bindings'
pkgver=5.0.0
pkgrel=1
url=https://github.com/Xilinx/Vitis-AI
arch=(x86_64)
license=(Apache-2.0)
checkdepends=(graphviz)
makedepends=(cmake ninja boost pybind11)
depends=(libunilog protobuf abseil-cpp boost-libs python python-numpy glibc libgcc libstdc++)
optdepends=('graphviz: render graph diagrams')
source=('libunilog-77cb9e6ad6749de55cf6de8d4959b1cb4b27020e.tar.gz::https://github.com/Xilinx/Vitis-AI/archive/77cb9e6ad6749de55cf6de8d4959b1cb4b27020e.tar.gz')
source+=(current-operator-test.patch)
sha256sums=(dbea6bd955ac7bd9ada3c6bd8ed1f3f27d5229607bc646548273caf926bd5760 b6186fb429674e9217c5bb215b406ba80ced764c07625cbda93c19a10f29bbfe)

prepare() {
  mv Vitis-AI-77cb9e6ad6749de55cf6de8d4959b1cb4b27020e source
  # A release archive has no .git directory for the runtime version query.
  sed -i 's/PROJECT_GIT_COMMIT_ID/"77cb9e6ad6749de55cf6de8d4959b1cb4b27020e"/' \
    source/src/vai_runtime/xir/src/xir/util/tool_function.cpp
  # Keep the upstream graph test, updated to the current required operator schema.
  patch -d source -Np1 -i "$srcdir/current-operator-test.patch"
  # Protobuf now marks serialization failures nodiscard; keep failure handling explicit.
  sed -i 's/printer.PrintToString(message, \&debug_string);/CHECK(printer.PrintToString(message, \&debug_string));/' \
    source/src/vai_runtime/xir/tools/cmd_dump_txt.cpp
}
build() {
  cmake -S source/src/vai_runtime/xir -B build -G Ninja -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr -DBUILD_SHARED_LIBS=ON -DBUILD_TEST=ON -DBUILD_PYTHON=ON \
    -DCMAKE_POLICY_VERSION_MINIMUM=3.5 -DCMAKE_FIND_PACKAGE_PREFER_CONFIG=ON \
    -Dprotobuf_MODULE_COMPATIBLE=ON
  cmake --build build
}
check() {
  cd build/test
  ./test_graph_impl.bin
}
package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 source/src/vai_runtime/xir/Copyright.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
