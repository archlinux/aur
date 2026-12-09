# Maintainer: lucas007 <lucaszhou007@163.com>

pkgname=python-mineru-vl-utils
_name=mineru_vl_utils
pkgver=2.0.10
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
sha512sums=('f797f88af931f554c58906e5be1de6b325f966fbd64d702bc6e13914e972fd52320589310bbeeb7aecbc0a0af8f23a361dc51572970814266f24ca3217502f2d')

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}
