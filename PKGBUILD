# Maintainer: Smoolak <smoolak@gmail.com>
# Contributor: Butui Hu <hot123tea123@gmail.com>

_pkgname=timm
pkgname=python-timm
pkgver=1.1.0
pkgrel=1
pkgdesc='PyTorch Image Models'
arch=('any')
url='https://github.com/huggingface/pytorch-image-models'
license=('Apache-2.0')
depends=(
  python-huggingface-hub
  python-numpy
  python-pillow
  python-pytorch
  python-safetensors
  python-scipy
  python-torchvision
  python-yaml
)
makedepends=(
  python-build
  python-installer
  python-pdm-backend
  python-wheel
)
checkdepends=('python-pytest')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('7cf3702cb014adc3915a6aef5653cca5b3f2598daddff9b09acd5ae1eb582e2a')

prepare() {
  cd "pytorch-image-models-$pkgver"
  # Torch 2.16 removed torch.jit.script. Compare the exported module with
  # eager execution on the same input for every pooling case.
  sed -i "/@pytest.mark.skipif.*TorchScript is unavailable/d" tests/test_layers_pool.py
  sed -i 's/scripted = torch.jit.script(pool)/scripted = torch.jit.script(pool) if hasattr(torch.jit, "script") else torch.export.export(pool, (x,)).module()/' tests/test_layers_pool.py
}

build() {
  cd "pytorch-image-models-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "pytorch-image-models-$pkgver"
  local _site
  _site=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
  python -m installer --destdir="$srcdir/check-root" dist/*.whl
  mkdir -p "$srcdir/test-run"
  cp -a tests train.py pyproject.toml "$srcdir/test-run/"
  cd "$srcdir/test-run"
  # Cover factories, checkpoint loading and core layers on CPU. The exhaustive
  # model matrix and network-hosted pretrained weights are outside this check.
  OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 PYTHONPATH="$srcdir/check-root$_site" \
    python -m pytest --import-mode=importlib -q \
      tests/test_factory.py tests/test_checkpoint_loading.py \
      tests/test_layers_drop.py tests/test_layers_pool.py
}

package() {
  cd "pytorch-image-models-$pkgver"
  python -m installer --destdir="${pkgdir}" dist/*.whl
}
# vim:set ts=2 sw=2 et:
