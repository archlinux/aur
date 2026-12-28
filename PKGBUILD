# Maintainer: Daniel Bershatsky <bepshatsky@yandex.ru>
# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=evaluate
pkgname=python-$_name
pkgver=0.4.6
pkgrel=1
pkgdesc='HuggingFace library for easily evaluating machine learning models and datasets'
arch=('any')
url="https://github.com/huggingface/$_name"
license=('Apache-2.0')
groups=('huggingface')
depends=('python'
         'python-datasets'
         'python-numpy'
         'python-dill'
         'python-pandas'
         'python-requests'
         'python-tqdm'
         'python-xxhash'
         'python-multiprocess'
         'python-fsspec'
         'python-aiohttp'
         'python-huggingface-hub'
         'python-packaging')
makedepends=('python-setuptools'
             'python-build'
             'python-installer'
             'python-wheel'
             'git')
checkdepends=('python-absl'
              'python-nltk'
              'python-pytest'
              'python-tensorflow'
              'python-pytorch'
              'python-accelerate'
              'python-rouge-score'
              'python-sacrebleu'
              'python-sacremoses'
              'python-scipy'
              'python-seqeval'
              'python-scikit-learn'
              'python-jiwer'
              'python-sentencepiece'
              'python-transformers'
              'python-unidecode'
              'python-six'
              'python-levenshtein'
              'python-matplotlib'
              'faiss-cpu'
              'python-sarge'
              'python-lxml'
              'python-beautifulsoup4'
              'ffmpeg')
optdepends=('python-tensorflow: tensorflow'

            'python-tensorflow-cuda: tensorflow_gpu'

            'python-pytorch: torch'

            'python-cookiecutter: template'
            'python-gradio: template'

            'python-transformers: evaluator'
            'python-scipy: evaluator')
_test_modules=('charcut'
               'cer'
               'bert_score'
               'mauve'
               'trectools'
               'bleurt'
               'coval'
               'math'
               'rl-reliability-metrics'
               'gin-config')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "charcut::git+https://github.com/BramVanroy/CharCut.git#tag=v1.1.1"
        "cer::git+https://github.com/BramVanroy/CharacTER.git#tag=v1.2.0"
        "bert_score::git+https://github.com/Tiiiger/bert_score.git#tag=v0.3.13"
        "mauve::git+https://github.com/krishnap25/mauve.git#commit=3531f6648f23ae8a5a235d96aa0f867394036004"
        "trectools::git+https://github.com/joaopalotti/trectools.git#commit=8a896def007e3d657eb29f820ee3de98e2f32691"
        "bleurt::git+https://github.com/google-research/bleurt.git#commit=cebe7e6f996b40910cfaa520a63db47807e3bf5c"
        "coval::git+https://github.com/ns-moosavi/coval.git#commit=87071a6293dc2e786dcfe2ed78e9369c17e41b3b"
        "math::git+https://github.com/hendrycks/math.git#commit=985bdc1696e88e8643f081a0ff4719da39f2ae2a"
        "rl-reliability-metrics::git+https://github.com/google-research/rl-reliability-metrics.git#commit=50da84ba3fd7c3a5aa211f3906811e1a80c8ed59"
        "gin-config::git+https://github.com/google/gin-config.git#tag=v0.1-alpha"
        "huggingface-hub-2.patch"
        "transformers-5.patch"
        "numpy-2.patch")
sha256sums=('f504992d7dc5a526a3b8e1fc0f7b990874ae0b3576d5cab92db6438f62e255c4'
            '6d2d5638bad18e196b626bcc640779f261e35b57913063e3698832e37a1467fa'
            '9dbd085e4a3fde89d4b035e8ff8ecd34759a61d049f51dca33f3bfc1758ad07b'
            '48d2670aa3e76cdbbf698fc187f32b0ef78df0671831300f9b839cda654fc0f9'
            'fd4055f9c61fee0474cd5fad71f0e553eaae966d22e77a5c3c9ae3320ffa70b5'
            '0941228ddc15b0d4b643bd0a39c14d81388aec93e3ae0ac582365c9e10c6b3cc'
            'eeeee0f15db9218aecd7a6d77f1853352a9e4fefb46dadbb5cd03c8bd8f582c6'
            '15471c4ec900795e86818d942c9bbabf66f120e85baceb7addf8baece01ab4b9'
            'b010d7fdb9894c4ed96f8f8ed925a0621669971620df47c9134c06e651c8d39e'
            'b01f79c6f538bf9e1e59ba39ebca9fed3ad85505dc10e7b0882248aba289ed23'
            'b2e192aa3a31bbe14134a9ada6e48d8179d731efd8c4af7f10b3aad57da2c446'
            '88c8768288839da4f8c551a45673c485c2e4d3cdf98a47e53204dd502d5e1363'
            'b8bc29b5f3521370be395c3729c6b96f5816a2cd5cde3d55d197c21d06aed68c'
            '74331f0afa86260c15756ac8e11cccf33968b3914033d61ddfcc3c06bd4b624b')

prepare() {
  cd "$_name-$pkgver"
  # python-huggingface-hub 2 raises httpx errors instead of requests ones, removed the Repository class evaluate-cli pushes with and needs the namespace of a dataset
  patch -Np1 -i ../huggingface-hub-2.patch
  # python-transformers 5 removed the TensorFlow models, several pipelines, some arguments of the metrics' calls and its example scripts: stop using them, and skip the tests of the question answering and text2text generation pipelines
  patch -Np1 -i ../transformers-5.patch
  # python-numpy 2 renamed trapz and prints scalars with their type, and python-scikit-learn changed a private function: follow them, and load the metrics of the slow tests from their folders
  patch -Np1 -i ../numpy-2.patch
  local module
  for module in "${_test_modules[@]}"; do
    # Remove stale build artifacts
    git -C "$srcdir"/"$module" clean -dfx
  done
  # python-numpy no longer converts an array of one element to a scalar
  sed -i 's/lambda x: x)\[0, :\]/lambda x: x.item())[0, :]/' "$srcdir"/rl-reliability-metrics/rl_reliability_metrics/metrics/metric_utils.py
}

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
  local module
  for module in "${_test_modules[@]}"; do
    python -m build --wheel --no-isolation "$srcdir"/"$module"
  done
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "$_name-$pkgver"
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  local module
  for module in "${_test_modules[@]}"; do
    test-env/bin/python -m installer "$srcdir"/"$module"/dist/*.whl
  done
  export HF_HOME="$srcdir"/hf-home
  export HF_HUB_DOWNLOAD_TIMEOUT=60
  export HF_ALLOW_CODE_EVAL=1
  export RUN_SLOW=1
  PATH="$PWD/test-env/bin:$PATH" test-env/bin/python -P -m pytest "${pytest_options[@]}" tests
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
