# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=pnnx
pkgver=20261020
pkgrel=1
pkgdesc="Convert PyTorch and ONNX models to ncnn networks"
arch=('x86_64')
url="https://github.com/Tencent/ncnn"
license=('BSD-3-Clause')
depends=(python-pytorch python-torchvision protobuf onnxruntime glibc libstdc++ libgcc)
makedepends=(cmake ninja)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('968d8d8e65ccadc803322f8238736176e0f9c929fcf484895f58a63e6b227127')

prepare() {
  # Registering passes in other translation units can precede construction
  # of the two global maps under LTO. Initialize each map on first use.
  python - "ncnn-$pkgver/tools/pnnx/src" <<'PYTHON'
from pathlib import Path
import sys
for filename, suffix in (("pass_level2.cpp", ""), ("pass_ncnn.cpp", "ncnn_")):
    file = Path(sys.argv[1]) / filename
    source = file.read_text()
    name = f"g_global_pnnx_{suffix}graph_rewriter_passes"
    typ = "std::map<int, std::vector<const GraphRewriterPass*> >"
    declaration = f"static {typ} {name};"
    assert source.count(declaration) == 1
    before, after = source.split(declaration)
    accessor = f"static {typ}& registry() {{ static {typ} passes; return passes; }}"
    file.write_text(before + accessor + after.replace(name, "registry()"))
PYTHON
  # System ONNX Runtime does not link the locally generated protobuf objects.
  echo 'target_link_libraries(pnnx PRIVATE onnxproto)' >> "ncnn-$pkgver/tools/pnnx/src/CMakeLists.txt"
  sed -i 's/fprintf(paramfp, type_to_string(/fprintf(paramfp, "%s", type_to_string(/g' "ncnn-$pkgver/tools/pnnx/src/ir.cpp"
}

build() {
  cmake -S "ncnn-$pkgver/tools/pnnx" -B build -G Ninja \
    -DCMAKE_CXX_FLAGS="$CXXFLAGS -DGLOG_USE_GLOG_EXPORT -I/usr/include/onnxruntime" -Dprotobuf_MODULE_COMPATIBLE=ON -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=None \
    -Donnxruntime_INSTALL_DIR=/usr \
    -DCMAKE_SKIP_RPATH=ON -DCMAKE_PREFIX_PATH="$(python -c 'import torch;print(torch.utils.cmake_prefix_path)')"
  cmake --build build --target pnnx --parallel 2
}

check() {
  export PATH="$srcdir/build/src:$srcdir/build:$PATH"
  (
dir=$(mktemp -d)
cd "$dir"
# Torch 2.16 retains the C++ serializer after removal of Python jit.trace.
c++ -std=c++20 -DGLOG_USE_GLOG_EXPORT -I/usr/include/torch/csrc/api/include -x c++ - -o fixture -ltorch -ltorch_cpu -lc10 -lglog -lgflags <<'CPP'
#include <torch/script.h>
int main() {
    torch::jit::Module module("Linear");
    module.register_parameter("weight", at::ones({2,4}), false);
    module.define(R"JIT(def forward(self, x: Tensor) -> Tensor:
    return torch.relu(torch.linear(x, self.weight, None))
)JIT");
    module.eval();
    module.save("linear.pt");
}
CPP
./fixture
pnnx linear.pt 'inputshape=[1,4]'
grep -q InnerProduct linear.ncnn.param
test -s linear.ncnn.bin
  )
}

package() {
  install -Dm755 build/src/pnnx "$pkgdir/usr/bin/pnnx"
  install -Dm644 "ncnn-$pkgver/LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
