# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-tensorflow-hub
pkgver=0.16.1
pkgrel=1
pkgdesc="Load and reuse TensorFlow SavedModel modules"
arch=('any')
url="https://github.com/tensorflow/hub"
license=('Apache-2.0')
depends=(python python-packaging python-tensorflow python-tf-keras python-numpy python-protobuf)
makedepends=(protobuf python-build python-installer python-wheel python-setuptools)
checkdepends=(python-pytest)
_tag=v0.16.1
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('ce6abd3f1d39d42333b07c608ae022ac09a3f5984b297b21436c3389d7b77af5')

build() {
  cd "hub-0.16.1"
  sed -i "s/from pkg_resources import parse_version/from packaging.version import parse as parse_version/" tensorflow_hub/__init__.py
  protoc -I. --python_out=. tensorflow_hub/*.proto
  # Expose the feature column implementation listed in upstream __all__.
  echo 'from tensorflow_hub.feature_column_v2 import text_embedding_column_v2' >> tensorflow_hub/__init__.py
  sed -i -e 's/assertRegexpMatches(/assertRegex(/g' -e 's/assertEquals(/assertEqual(/g' tensorflow_hub/*_test.py
  cp tensorflow_hub/pip_package/setup.py .
  python -m build --wheel --no-isolation
}

check() {
  local site="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -m installer --destdir="$srcdir/check" "hub-0.16.1"/dist/*.whl
  export PYTHONPATH="$site"
  python -P - <<'PY'
import tempfile
import tensorflow as tf
import tensorflow_hub as hub
class Double(tf.Module):
    @tf.function(input_signature=[tf.TensorSpec([None],tf.float32)],autograph=False)
    def __call__(self,x):
        return x*2
with tempfile.TemporaryDirectory() as root:
    tf.saved_model.save(Double(),root)
    restored=hub.load(root)
    assert restored(tf.constant([1.,2.])).numpy().tolist()==[2.,4.]
    layer=hub.KerasLayer(root)
    assert layer(tf.constant([4.])).numpy().tolist()==[8.]
PY
  # Keep TensorFlow flags and resolver caches isolated between upstream suites.
  export TEST_SRCDIR="$srcdir/hub-$pkgver" TF_NUM_INTEROP_THREADS=1 TF_NUM_INTRAOP_THREADS=1
  local suite
  for suite in "$TEST_SRCDIR"/tensorflow_hub/*_test.py; do
    python -P - "$suite" <<'PY'
import os, sys, pytest, tensorflow
from absl import flags
flags.FLAGS([sys.argv[0]])
if 'test_srcdir' in flags.FLAGS:
    flags.FLAGS.test_srcdir=os.environ['TEST_SRCDIR']
raise SystemExit(pytest.main(['--import-mode=importlib','-q',sys.argv[1]]))
PY
  done
}

package() {
  cd "hub-0.16.1"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
