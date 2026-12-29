# Maintainer: Will Handley <wh260@cam.ac.uk>
# Contributor: SteamedFish <steamedfish@hotmail.com>
pkgname=python-nemo-toolkit
pkgver=3.1.0
pkgrel=3
pkgdesc="NeMo - a toolkit for Conversational AI and Speech/NLP processing by NVIDIA"
arch=(any)
url="https://github.com/NVIDIA-NeMo/Speech"
license=(Apache-2.0)
depends=('python>=3.12' python-numpy python-pytorch python-tqdm python-scikit-learn
         python-protobuf python-huggingface-hub python-fsspec python-onnx python-setuptools
         tensorboard python-wrapt python-datasets python-sentencepiece python-soundfile
         python-psutil python-torchaudio python-librosa python-einops python-filelock
         python-smart_open python-text-unidecode 'python-lhotse>=2' python-cuda-bindings
         python-braceexpand python-kaldialign python-pandas python-scipy python-hydra-core
         python-omegaconf python-numba python-transformers python-pytorch-lightning
         python-torchmetrics python-webdataset 'python-lightning>=2.6.6')
checkdepends=(python-pytest)
optdepends=("python-nv-one-logger-core>=2.3.1: Lightning telemetry"
            "python-nv-one-logger-training-telemetry>=2.3.1: Lightning telemetry"
            "python-nv-one-logger-pytorch-lightning-integration>=2.3.1: Lightning telemetry" )
makedepends=(python-build python-installer python-wheel)
source=("https://files.pythonhosted.org/packages/fe/1c/17582d9d066a18b774cdcf612ed762ae904155439bbf35a74d34c07fe1b4/nemo_toolkit-${pkgver}.tar.gz"
        'streaming.patch' 'test_eou_output.py')
sha256sums=('cf1b895b208e66357215155521bed873cdf712094f14400fc99660f28c1c8495'
            'eb4a5216c933ad91b2efc97170996afa574c4ed512879c468e5c050f2dcfd86a'
            '38cac8c10d5e26dd57ad2d6db2410a3067d3888e99a63e9b1485250d8072f501')

prepare() {
  cd "nemo_toolkit-${pkgver}"
  # Keep top-level scripts, examples and tests out of the Python namespace.
  sed -i 's/setuptools.find_packages()/setuptools.find_packages(include=["nemo", "nemo.*"])/' setup.py
  # Derive the version from this source release even during an upgrade.
  sed -i '/^try:$/,/^    __version__ = _source_tree_version()$/c __version__ = _BASE_VERSION' nemo/package_info.py
  # Restore on CPU before moving to the inference device and expose silent utterance boundaries.
  patch -Np1 -i "$srcdir/streaming.patch"
  # PyTorch 2.16 removed torch.jit.script. Run these functions eagerly,
  # as in NVIDIA-NeMo/NeMo@3e6c5d03cc (the import-time decorators only).
  find nemo/collections -name '*.py' -exec sed -i '/^@torch[.]jit[.]script$/d' {} +
}

build() {
  cd "nemo_toolkit-${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  cd "nemo_toolkit-${pkgver}"
  python -m installer --destdir="$srcdir/check" dist/*.whl
  local site=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
  cd "$srcdir/check$site"
  python -c "import nemo; assert nemo.__version__ == '$pkgver'"
  python -m pytest -q "$srcdir/test_eou_output.py"
}

package() {
  cd "nemo_toolkit-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
