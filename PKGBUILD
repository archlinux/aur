# Maintainer: lalala <lalala_233@qq.com>
pkgname=python-comfy-aimdo
_name=${pkgname#python-}
_py=cp39
pkgver=0.6.0
pkgrel=1
pkgdesc="AI Model Dynamic Offloader for ComfyUI"
arch=('x86_64' 'aarch64')
url="https://github.com/Comfy-Org/comfy-aimdo/"
license=('GPL-3.0')
depends=('python-pytorch')
makedepends=('python-build' 'python-installer' 'python-wheel')
optdepends=(
    'nvidia-utils: CUDA runtime for NVIDIA GPUs'
    'rocm-hip-runtime: ROCm runtime for AMD GPUs'
)

_filename_x86_64=${_name//-/_}-$pkgver-$_py-abi3-manylinux2014_x86_64.manylinux_2_17_x86_64.whl
_filename_aarch64=${_name//-/_}-$pkgver-$_py-abi3-manylinux2014_aarch64.manylinux_2_17_aarch64.whl
source_x86_64=("https://files.pythonhosted.org/packages/$_py/${_name::1}/$_name/${_filename_x86_64}")
source_aarch64=("https://files.pythonhosted.org/packages/$_py/${_name::1}/$_name/${_filename_aarch64}")
noextract=("${_filename_x86_64}" "${_filename_aarch64}")
sha512sums_x86_64=('1fe8fd6b2e5cad5dc4d8906b40c515e3ce5c090ec6746aa698d7c3419ef00fe1a7f568b6218af379ee6c8cf316b8338423962f8869f6a92e00237d9e062e241d')
sha512sums_aarch64=('0f57eeb05763f1cad260058e56be1835582b135b8df9ce60bdac1b23214a49d892649151de08ae130d5d7f2b354efb1ac3df8e2c03015dee0cf554323a5693d4')

# build() {
#   cd ${_name//-/_}-${pkgver}
#   python -m build --wheel --no-isolation
# }

package() {
  # cd ${_name//-/_}-${pkgver}
  local _filename
  _filename=${_filename_x86_64}
  [[ "$CARCH" = "aarch64" ]] && _filename=${_filename_aarch64}
  python -m installer --destdir="$pkgdir" "$_filename"
}
