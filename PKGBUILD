# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-onnxslim
pkgver=0.1.101
pkgrel=1
pkgdesc='Optimize and simplify ONNX models'
arch=(any)
url=https://github.com/inisis/OnnxSlim
license=(MIT)
depends=(python python-numpy python-onnx 'python-sympy>=1.13.3' python-mpmath python-packaging python-colorama python-ml-dtypes)
makedepends=(python-build python-installer python-hatchling)
checkdepends=(python-pytest python-pytest-xdist python-onnxruntime python-pytorch python-onnxscript python-parameterized python-torchvision)
optdepends=('python-onnxruntime: model validation, constant folding and FP16 conversion' 'python-colored: colored GraphSurgeon logs' 'python-wcwidth: wide-character table formatting')
source=(python-onnxslim-v0.1.101.tar.gz::https://github.com/inisis/OnnxSlim/archive/refs/tags/v0.1.101.tar.gz arch-hatchling.patch packaged-cli-tests.patch)
sha256sums=(ecd77859f2cf24fcda8eb3e1c7c30ffdd6d4d118c071d6da18a7bbd9249f668e 5b087d920198347d197fa81a449d9a641cb214b0f93e8ab421c84ca5d377d041 158c14bd4cccb2de8e8078e8243c2b2b4e1a18fca1e70528ca99c0795324f465)

prepare() {
  cd "OnnxSlim-$pkgver"
  # The public onnxconverter-common source archive is unavailable.
  # Use ONNX Runtime's float16 converter, exercised by the CLI tests.
  sed -i 's/from onnxconverter_common import float16/from onnxruntime.transformers import float16/' onnxslim/core/__init__.py
  patch -Np1 -i "$srcdir/arch-hatchling.patch"
  patch -Np1 -i "$srcdir/packaged-cli-tests.patch"
}
build() {
  cd "OnnxSlim-$pkgver"
  python -m build --wheel --no-isolation
}
check() {
  cd "OnnxSlim-$pkgver"
  python -m installer --destdir="$srcdir/check-root" dist/*.whl
  local site_packages=$(python -c 'import site; print(site.getsitepackages()[0])')
  cp -r tests "$srcdir/check-root/tests"
  cd "$srcdir/check-root"
  export PYTHONPATH="$srcdir/check-root$site_packages:$PWD/tests"
  export PATH="$srcdir/check-root/usr/bin:$PATH"
  export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
  # The two upstream tests use the author's private /data/modelzoo path.
  # Generate expanded LayerNormalization (axis 0, opset 18) and QuickGELU.
  sed -i 's|/data/modelzoo|modelzoo|g' tests/test_{pattern_generator,symbolic_shape_inference}.py
  python - <<'PY'
from pathlib import Path
import onnx
from onnx import TensorProto, helper

def destination(name):
    path = Path("modelzoo",name,name+".onnx")
    path.parent.mkdir(parents=True,exist_ok=True)
    return path

name = "layer_normalization_2d_axis0_expanded_ver18"
def value(label):
    return helper.make_tensor_value_info(label,TensorProto.FLOAT,[2,8])

axes=helper.make_tensor("axes", TensorProto.INT64, [2], [0,1])
eps=helper.make_tensor("epsilon", TensorProto.FLOAT, [], [1e-5])
weight=helper.make_tensor("weight", TensorProto.FLOAT, [2,8], [1.]*16)
bias=helper.make_tensor("bias", TensorProto.FLOAT, [2,8], [0.]*16)
node=helper.make_node
graph=helper.make_graph([
    node("ReduceMean",["x","axes"],["mean"],keepdims=1),
    node("Sub",["x","mean"],["centered"]),
    node("Mul",["centered","centered"],["square"]),
    node("ReduceMean",["square","axes"],["variance"],keepdims=1),
    node("Add",["variance","epsilon"],["stable"]),
    node("Sqrt",["stable"],["std"]),
    node("Div",["centered","std"],["normalized"]),
    node("Mul",["normalized","weight"],["weighted"]),
    node("Add",["weighted","bias"],["y"]),
],name,[value("x")],[value("y")],[axes,eps,weight,bias])
model=helper.make_model(graph,opset_imports=[helper.make_opsetid("",18)])
onnx.checker.check_model(model)
onnx.save(model,destination(name))
scale = helper.make_tensor("scale",TensorProto.FLOAT,[],[1.702])
graph = helper.make_graph([
    helper.make_node("Mul",["x","scale"],["scaled"]),
    helper.make_node("Sigmoid",["scaled"],["gate"]),
    helper.make_node("Mul",["x","gate"],["y"]),
], "quick_gelu", [value("x")], [value("y")], [scale])
model = helper.make_model(graph,opset_imports=[helper.make_opsetid("",18)])
onnx.checker.check_model(model)
onnx.save(model,destination("quick_gelu"))
PY
  # Generated-graph, pattern, inference and CLI regressions. External model-zoo,
  # downloaded networks and third-party exporter benchmarks are separate suites.
  python -m pytest -v -n "${CMAKE_BUILD_PARALLEL_LEVEL:-2}" \
    --junitxml="$srcdir/pytest-results.xml" \
    tests/test_cli_main.py tests/test_utils.py tests/test_pattern_matcher.py \
    tests/test_pattern_generator.py tests/test_dead_node_elimination.py \
    tests/test_subexpression_elimination.py tests/test_elimination_patterns.py \
    tests/test_fusion_patterns.py tests/test_symbolic_shape_inference.py \
    tests/test_shape_folding.py tests/test_coverage.py \
    tests/test_graph_validity_regressions.py tests/test_issue_reproducers.py
}
package() {
  cd "OnnxSlim-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
