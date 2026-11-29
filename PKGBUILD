# Maintainer: lalala <lalala_233@qq.com>
pkgname=python-comfyui-frontend-package
_name=${pkgname#python-}
pkgver=1.59.6
pkgrel=1
pkgdesc="Official front-end implementation of ComfyUI"
arch=('any')
url="https://github.com/Comfy-Org/ComfyUI_frontend/"
license=('GPL-3.0')
depends=('python')
makedepends=(python-build python-installer python-wheel)
source=("https://files.pythonhosted.org/packages/source/${_name:0:1}/${_name}/${_name//-/_}-${pkgver}.tar.gz")
sha512sums=('b3f618e1cafa03652be28ba2ed0d462c09aeabf943d3ecbe1b3a75809541c4b0e0488114fda27f4570e746dfbdcc50b3fbeb594432d5eb76915e035bde2bf88e')

build() {
  # See https://github.com/Comfy-Org/ComfyUI_frontend/blob/v1.52.7/comfyui_frontend_package/setup.py
  export COMFYUI_FRONTEND_VERSION=${pkgver}
  cd ${_name//-/_}-${pkgver}
  python -m build --wheel --no-isolation
}

package() {
  cd ${_name//-/_}-${pkgver}
  python -m installer --destdir="$pkgdir" dist/*.whl
}
