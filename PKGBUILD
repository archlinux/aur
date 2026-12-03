# Maintainer: lucas007 <lucaszhou007@163.com>

pkgname=python-mineru-vl-utils
_name=mineru_vl_utils
pkgver=2.0.9
pkgrel=1
pkgdesc='Utilities for MinerU vision-language models'
arch=('any')
url='https://github.com/opendatalab/MinerU'
license=('Apache-2.0')
depends=('python' 'python-httpx' 'python-httpx-retries' 'python-aiofiles' 'python-pillow' 'python-pydantic' 'python-loguru' 'python-tqdm')
# NOTE: namcap statically reports a missing "python-pytorch" because it does
# not resolve the provides= from python-pytorch-rocm-gfx90a-bin. That gfx90a
# package is the intended provider and conflicts with generic torch builds.
optdepends=(
  'python-pytorch-rocm-gfx90a-bin: gfx90a torch for local transformers/MLX VLM engine'
  'python-safetensors: local transformers/MLX VLM engine'
  'python-transformers: local transformers VLM engine'
  'python-vllm-rocm-aiter-gfx90a-git: gfx90a vLLM engine'
  'python-accelerate: local transformers VLM engine'
)
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("${_name}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/m/mineru_vl_utils/mineru_vl_utils-${pkgver}.tar.gz")
sha512sums=('8220c7efd62d2603d69f0b1a7ba16b90f28b2d847f4fa0f954ab01cf30cc99738f4d842d5dfb1f2b3b207f7ac19883e1c5808a8dde0f9fb3f667ad5a8cf6f0e4')

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}
