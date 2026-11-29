# Maintainer: lalala <lalala_233@qq.com>
pkgname=python-comfyui-embedded-docs
_name=${pkgname#python-}
pkgver=0.5.17
pkgrel=1
pkgdesc="Embedded documentation for ComfyUI nodes"
arch=('any')
url="https://github.com/Comfy-Org/embedded-docs/"
license=('GPL-3.0')
depends=('python')
makedepends=(python-build python-installer python-wheel python-setuptools)
source=("https://files.pythonhosted.org/packages/source/${_name:0:1}/${_name}/${_name//-/_}-${pkgver}.tar.gz")
sha512sums=('095f70e4bac1ecca4bda1817f9d5ac43a674137b2b3a126d36080c88a49a7a3196d52112175f753e45b32a129dff170d4a2ad915c9f2583e9f94cd690fdfbdf8')

build() {
  cd ${_name//-/_}-${pkgver}
  python -m build --wheel --no-isolation
}

package() {
  cd ${_name//-/_}-${pkgver}
  python -m installer --destdir="$pkgdir" dist/*.whl
}
