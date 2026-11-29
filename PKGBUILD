# Maintainer: lalala <lalala_233@qq.com>
_pkgname=python-comfy-kitchen
pkgname=${_pkgname}-cuda
_name=${_pkgname#python-}
_py=cp312
pkgver=0.2.41
pkgrel=1
pkgdesc="Fast Kernel Library for ComfyUI with multiple compute backends"
arch=('x86_64' 'aarch64')
url="https://github.com/Comfy-Org/comfy-kitchen"
license=('MIT')
depends=('python' 'cuda' 'python-pytorch-cuda')
provides=("python-comfy-kitchen=$pkgver")
conflicts=('python-comfy-kitchen')
makedepends=(python-build python-installer python-wheel python-setuptools)

_filename_x86_64=${_name//-/_}-$pkgver-$_py-abi3-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl
_filename_aarch64=${_name//-/_}-$pkgver-$_py-abi3-manylinux_2_26_aarch64.manylinux_2_28_aarch64.whl
source_x86_64=("https://files.pythonhosted.org/packages/$_py/${_name::1}/$_name/${_filename_x86_64}")
source_aarch64=("https://files.pythonhosted.org/packages/$_py/${_name::1}/$_name/${_filename_aarch64}")
noextract=("${_filename_x86_64}" "${_filename_aarch64}")
sha512sums_x86_64=('b596a9beccb30bf9186b82acc0368406e4c51df025d3461e2c8f8694da93ad4d38426de214110da85fd6c708c661ff887e7ebbfd71c3cef584624ee13104b2a0')
sha512sums_aarch64=('87de5eb020fb338fba68aa10217e045ffb92eab6a08b96632112afa249648cc7aace112c8cb6db132a24cfe82eab12a97dd445ad5920d33905198d1704468340')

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
