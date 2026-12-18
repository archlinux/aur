# Maintainer: gilcu3
# Previous Maintainer: Ben Alex <ben.alex@acegi.com.au>
# Contributor: Ben Alex <ben.alex@acegi.com.au>

_pkgname=tflite-runtime
pkgname=python-$_pkgname
pkgver=2.22.0
pkgrel=1
pkgdesc='TensorFlow Lite Python bindings'
arch=('x86_64')
url='https://www.tensorflow.org/lite/'
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++' 'python' 'python-numpy')
makedepends=('cmake' 'ninja' 'pybind11' 'python-build' 'python-installer'
             'python-setuptools' 'python-wheel')
source=("tensorflow-$pkgver.tar.gz::https://github.com/tensorflow/tensorflow/archive/refs/tags/v$pkgver.tar.gz"
        '__init__.py.in'
        'test_tflite_runtime.py')
sha256sums=('9e46fa040ad7f960555679515b189ba2b342fd4c96517c952eee490b0eb52a91'
            '5b457e53d14aacc11589449f81fdb4f5c8e7b247e337600c790a91cc2752fd32'
            'd0881a277480637bbb143b8ae1bb18bdffa3cb6667ef744c8e6cb121aa7e331a')

_tflite=tensorflow-$pkgver/tensorflow/lite

prepare() {
  # The TFLite CMake build hardcodes an old TF version, sync it with pkgver
  local _major _minor _patch
  IFS=. read -r _major _minor _patch <<< "$pkgver"
  sed -E -i \
    -e "s/(TF_MAJOR_VERSION[ =])[0-9]+/\1$_major/" \
    -e "s/(TF_MINOR_VERSION[ =])[0-9]+/\1$_minor/" \
    -e "s/(TF_PATCH_VERSION[ =])[0-9]+/\1$_patch/" \
    $_tflite/CMakeLists.txt $_tflite/version.h
}

build() {
  # Based on tensorflow/lite/tools/pip_package/build_pip_package_with_cmake.sh
  # Keep $srcdir out of the __FILE__ strings used in error messages
  CFLAGS+=" -ffile-prefix-map=$srcdir/="
  CXXFLAGS+=" -ffile-prefix-map=$srcdir/="
  # Python, pybind11 and numpy headers
  CXXFLAGS+=" $(pybind11-config --includes) $(numpy-config --cflags)"

  # Third party dependencies (abseil, eigen, XNNPACK, ...) are pinned by
  # upstream and downloaded by CMake at configure time
  cmake -S $_tflite -B build -G Ninja -Wno-dev \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
    -DTENSORFLOW_SOURCE_DIR="$srcdir/tensorflow-$pkgver" \
    -DOVERRIDABLE_FETCH_CONTENT_GIT_REPOSITORY_AND_TAG_TO_URL=ON
  cmake --build build -t _pywrap_tensorflow_interpreter_wrapper

  # Assemble the python package
  rm -rf wheel && mkdir -p wheel/tflite_runtime
  cp $_tflite/tools/pip_package/setup_with_binary.py wheel/setup.py
  cp $_tflite/tools/pip_package/MANIFEST.in wheel/
  cp $_tflite/python/interpreter.py \
     $_tflite/python/metrics/metrics_interface.py \
     $_tflite/python/metrics/metrics_portable.py \
     build/_pywrap_tensorflow_interpreter_wrapper.so \
     wheel/tflite_runtime/
  sed "s/@VERSION@/$pkgver/g" __init__.py.in > wheel/tflite_runtime/__init__.py

  cd wheel
  PROJECT_NAME=tflite_runtime PACKAGE_VERSION=$pkgver \
    python -m build --wheel --no-isolation
}

check() {
  PYTHONPATH="$srcdir/wheel" python test_tflite_runtime.py $_tflite/testdata
}

package() {
  cd wheel
  python -m installer --destdir="$pkgdir" dist/*.whl
}
