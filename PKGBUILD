# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-verl
_pkgname=verl
pkgver=0.9.1
pkgrel=1
pkgdesc="Volcano Engine Reinforcement Learning for LLMs"
arch=('any')
url="https://github.com/volcengine/verl"
license=('Apache-2.0')
depends=(
    'python>=3.10'
    'python<3.15'
    'python-transferqueue>=0.1.9.dev0'
    'python-accelerate'
    'python-codetiming'
    'python-datasets'
    'python-dill'
    'python-hydra-core'
    'python-numpy>=2.0'
    'python-pandas'
    'python-peft'
    'python-pyarrow>=19'
    'pybind11'
    'python-pylatexenc'
    'python-ray>=2.41.0'
    'python-torchdata'
    'python-tensordict>=0.10.0'
    'python-tensordict<0.16'
    'python-transformers>=5.5.3'
    'python-transformers<5.25'
    'python-wandb'
    'python-packaging'
    'tensorboard'
    'python-cachetools'
    'python-fastapi'
    'python-nvtx'
    'uvicorn'
)
makedepends=(
    'python-build'
    'python-installer'
    'python-wheel'
    'python-setuptools'
)
optdepends=(
    'python-pytest: test extra'
    'python-pre-commit: test extra'
    'py-spy: test extra'
    'python-pytest-asyncio: test extra'
    'python-pytest-rerunfailures: test extra'
    'python-mathruler: geo extra'
    'python-torchvision: geo extra'
    'python-qwen-vl-utils: image and video preprocessing'
    'python-torchcodec: video decoding'
    'ffmpeg: shared libraries for video decoding'
    'python-liger-kernel: gpu extra'
    'python-flash-attn: gpu extra'
    'python-math-verify: math extra'
    'python-vllm: vllm extra'
    'python-sglang: sglang extra'
    'python-trl: trl extra'
    'python-mbridge: mcore extra'
    'python-tensorrt-llm: trtllm extra'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('cef878a5ccc98491dd33af8aed0572ce44bae8e81d95897d8c4ba23e2b68a218')

prepare() {
    cd "$srcdir/$_pkgname-$pkgver"

    # Exercise Python 3.14 and Arch's TensorDict and Transformers versions
    # against the installed wheel and upstream CPU suites.
    sed -i 's/requires-python = ">=3.10,<3.13"/requires-python = ">=3.10,<3.15"/' pyproject.toml
    sed -i 's/tensordict>=0.8.0,<=0.10.0,!=0.9.0/tensordict>=0.10.0,<0.16/g' setup.py pyproject.toml
    sed -i 's/transformers>=5.5.3,!=5.6.0,<5.11/transformers>=5.5.3,!=5.6.0,<5.25/g' setup.py
}
build() {
    cd "$srcdir/$_pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

checkdepends=('python-pytest' 'python-pytest-asyncio')

check() {
    local site
    site=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
    python -m installer --destdir="$srcdir/check-root" "$srcdir/$_pkgname-$pkgver"/dist/*.whl
    mkdir -p "$srcdir/check-suite"
    cp -a "$srcdir/$_pkgname-$pkgver/tests" "$srcdir/check-suite/"
    cd "$srcdir/check-suite"
    PYTHONPATH="$srcdir/check-root$site:$PWD" python -P -m pytest -ra --import-mode=importlib \
        tests/test_protocol_on_cpu.py tests/test_protocol_v2_on_cpu.py tests/utils/test_config_on_cpu.py
}

package() {
    cd "$srcdir/$_pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
