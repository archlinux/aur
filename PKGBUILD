# Maintainer: lucas007 <lucaszhou007@163.com>

pkgname=python-mineru-vl-utils
_name=mineru_vl_utils
pkgver=2.1.0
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
sha512sums=('ff17fb1dd5c0f8639887e537ca1d20e66faf31a1348b2840ba294be732154a01fdaa736d850eea1d86ca46e4e4c04247a80a7a2ad7f2204df1906c96d925cbe0')

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}
