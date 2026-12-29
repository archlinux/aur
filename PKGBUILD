# Maintainer: Will Handley <wh260@cam.ac.uk>
# Contributor: SteamedFish <steamedfish@hotmail.com>
pkgname=python-nemo-toolkit
pkgver=3.1.0
pkgrel=2
pkgdesc="NeMo - a toolkit for Conversational AI and Speech/NLP processing by NVIDIA"
arch=(any)
url="https://github.com/nvidia/nemo"
license=(Apache-2.0)
depends=(python python-numpy python-pytorch python-tqdm python-scikit-learn python-protobuf python-huggingface-hub python-fsspec python-onnx python-numexpr python-dateutil python-ruamel-yaml python-setuptools tensorboard python-wrapt wget python-pytest python-datasets python-onnxruntime python-sentencepiece python-websockets python-h5py python-tiktoken python-soundfile python-psutil python-torchaudio python-librosa python-einops python-torchvision python-filelock python-smart_open python-text-unidecode 'python-lhotse>=2')
optdepends=("python-nv-one-logger-core>=2.3.1: Lightning telemetry"
            "python-nv-one-logger-training-telemetry>=2.3.1: Lightning telemetry"
            "python-nv-one-logger-pytorch-lightning-integration>=2.3.1: Lightning telemetry"
            "python-numba: GPU/CPU acceleration" "python-transformers: NLP models (core extra)" "python-hydra-core: config management (core extra)" "python-omegaconf: structured config (core extra)" "python-torchmetrics: metrics tracking (AUR: python-torchmetrics)" "python-webdataset: streaming dataset support (AUR: python-webdataset)" "python-lightning>=2.6.6: Lightning-based collections such as ASR")
makedepends=(python-build python-installer python-wheel)
source=("https://files.pythonhosted.org/packages/fe/1c/17582d9d066a18b774cdcf612ed762ae904155439bbf35a74d34c07fe1b4/nemo_toolkit-${pkgver}.tar.gz"
        'streaming.patch')
sha256sums=('cf1b895b208e66357215155521bed873cdf712094f14400fc99660f28c1c8495'
            'eb4a5216c933ad91b2efc97170996afa574c4ed512879c468e5c050f2dcfd86a')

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

package() {
  cd "nemo_toolkit-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
