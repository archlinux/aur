# Maintainer: lucas007 <lucaszhou007@163.com>

pkgname=python-mineru-vl-utils
_name=mineru_vl_utils
pkgver=2.1.1
pkgrel=1
pkgdesc='Utilities for MinerU vision-language models'
arch=('any')
url='https://github.com/opendatalab/MinerU'
license=('Apache-2.0')
depends=('python' 'python-httpx' 'python-httpx-retries' 'python-aiofiles' 'python-pillow' 'python-pydantic' 'python-loguru' 'python-tqdm')
# NOTE: namcap statically reports a missing "python-pytorch" because it does
# not resolve the provides= from a python-pytorch-rocm-<arch> implementation.
# Such an implementation is the intended provider and conflicts with generic
# torch builds.
optdepends=(
  'python-pytorch-rocm-arch-bundle: ROCm torch for local transformers/MLX VLM engine'
  'python-safetensors: local transformers/MLX VLM engine'
  'python-transformers: local transformers VLM engine'
  'python-vllm-rocm-arch-bundle: ROCm vLLM engine'
  'python-accelerate: local transformers VLM engine'
)
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("${_name}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/m/mineru_vl_utils/mineru_vl_utils-${pkgver}.tar.gz")
sha512sums=('d5e8c72b21228c9ca40bb684d0a91ff71a9502b28de7ef6fe3ff9f1a6939791bce4cd53a6956b2738cedd329fc3b1376153ac580410261fd29fda50ea585ffc7')

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}
