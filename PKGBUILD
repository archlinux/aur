# Maintainer: lalala <lalala_233@qq.com>
pkgname=python-comfy-kitchen
_name=${pkgname#python-}
_py=py3
pkgver=0.2.41
pkgrel=1
pkgdesc="Fast Kernel Library for ComfyUI with multiple compute backends"
arch=('any')
url="https://github.com/Comfy-Org/comfy-kitchen"
license=('MIT')
depends=('python' 'python-pytorch')
provides=("python-comfy-kitchen=$pkgver")
conflicts=('python-comfy-kitchen-cuda')
makedepends=(python-build python-installer python-wheel python-setuptools)

_filename=${_name//-/_}-$pkgver-$_py-none-any.whl
source=("https://files.pythonhosted.org/packages/$_py/${_name::1}/$_name/${_filename}")
noextract=("${_filename}")
sha512sums=('04f689525bdd41ea72685fa1a199e531ff82984302a35064c5948b8022146ee6043ef39982caf22a6f81169451b556229167ee71c782923f3aee6936bc277628')

# build() {
#   cd ${_name//-/_}-${pkgver}
#   python -m build --wheel --no-isolation
# }

package() {
  # cd ${_name//-/_}-${pkgver}
  python -m installer --destdir="$pkgdir" ${_filename}
}
