# Maintainer: Daniel Bershatsky <bepshatsky@yandex.ru>
# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=optimum
pkgname=python-$_name
pkgver=2.3.1
pkgrel=1
pkgdesc='Hardware optimization tools for training and inference of transformers and diffusers'
arch=('any')
url="https://github.com/huggingface/$_name"
license=('Apache-2.0')
groups=('huggingface')
depends=('python'
         'python-transformers'
         'python-pytorch'
         'python-packaging'
         'python-numpy'
         'python-huggingface-hub')
makedepends=('python-setuptools'
             'python-build'
             'python-installer'
             'python-wheel')
checkdepends=('python-pytest'
              'python-parameterized'
              'python-pillow'
              'python-torchvision'
              'python-onnx'
              'python-onnxscript'
              'python-onnxruntime')
optdepends=('python-optimum-amd: amd'

            'python-optimum-furiosa: furiosa'

            'python-optimum-graphcore: graphcore'

            'python-optimum-habana: habana'

            'python-optimum-intel: intel'

            'python-optimum-intel: ipex'

            'python-optimum-intel: nncf'
            'python-nncf: nncf'

            'python-optimum-intel: neural-compressor'

            'python-optimum-onnx: onnx'

            'python-optimum-onnx: onnxruntime'
            'python-onnxruntime: onnxruntime'

            'python-optimum-onnx: onnxruntime-gpu'
            'python-onnxruntime-cuda: onnxruntime-gpu'

            'python-optimum-intel: openvino'
            'python-nncf: openvino'
            'python-openvino: openvino'
            'python-openvino-tokenizers: openvino'

            'python-optimum-quanto: quanto'

            'python-optuna: benchmark'
            'python-tqdm: benchmark'
            'python-scikit-learn: benchmark'
            'python-seqeval: benchmark'
            'python-torchvision: benchmark'
            'python-evaluate: benchmark')
_onnx_commit=46533fb66570021f52a39d77112b703762fdaada
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "$_name-onnx-$_onnx_commit.tar.gz::$url-onnx/archive/$_onnx_commit.tar.gz"
        "httpx.patch"
        "transformers-5.patch"
        "optimum-onnx-transformers-5.patch")
sha256sums=('3762b5bc3e1f213290517bb6f284f4b7591da91afcad592cd4e10ba403de0e10'
            '7ab8c6a46aa580d531b582daae47753a0a28fb5d0f21d7a0a516176955319a4c'
            'eea214558fb089fd68191f35c62724ad0e0200ad7f57a9f5376ab74bf6a2e990'
            '8f8c6b1ff81da85914554e1b58118dec2287688f3bdb328cbc950268580c51b5'
            '61ea913a1d20c507597c8cdfa8aa4bc3cffde4835148fc8ba9aee0647807a583')

prepare() {
  cd "$_name-$pkgver"
  # python-huggingface-hub raises httpx errors, which the requests ones never match: catch the httpx ones, as upstream does now
  patch -Np1 -i ../httpx.patch
  # python-transformers 5 removed its fx tracer and five pipelines, and the models of three tests no longer load here: trace the test models with torch.fx, skip the tests of these pipelines and use other models
  patch -Np1 -i ../transformers-5.patch
  cd "$srcdir"/"$_name-onnx-$_onnx_commit"
  # python-transformers 5 replaced the function that loads the pipelines' models and renamed past_key_values to cache: load the ONNX Runtime models again and export them with the new names
  patch -Np1 -i ../optimum-onnx-transformers-5.patch
}

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
  cd "$srcdir"/"$_name-onnx-$_onnx_commit"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "$_name-$pkgver"
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -m installer "$srcdir"/"$_name-onnx-$_onnx_commit"/dist/*.whl
  export HF_HOME="$srcdir"/hf-home
  export HF_HUB_DOWNLOAD_TIMEOUT=60
  export RUN_SLOW=1
  export DISABLE_SAFETENSORS_CONVERSION=1
  PATH="$PWD/test-env/bin:$PATH" test-env/bin/python -P -m pytest "${pytest_options[@]}" tests/cli tests/common tests/exporters tests/fx/optimization tests/pipelines tests/utils
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
