# Maintainer: lalala <lalala_233@qq.com>
pkgname=python-comfyui-workflow-templates-media-assets-03
_name=${pkgname#python-}
pkgver=0.1.4
pkgrel=1
pkgdesc="Media assets bundle 03 for ComfyUI workflow templates"
arch=('any')
url="https://github.com/Comfy-Org/workflow_templates/"
license=('MIT')
depends=('python')
makedepends=(python-build python-installer python-wheel python-setuptools)
source=("https://files.pythonhosted.org/packages/source/${_name:0:1}/${_name}/${_name//-/_}-${pkgver}.tar.gz")
sha512sums=('04a82b549214a5c34eac8ed3be9477da6e735aee006895766b53b4b5bf12e66992ef9ad08b9557d7e7752a200be04c1254846e8e3db75155090fa2badcf20060')

build() {
  cd ${_name//-/_}-${pkgver}
  python -m build --wheel --no-isolation
}

package() {
  cd ${_name//-/_}-${pkgver}
  python -m installer --destdir="$pkgdir" dist/*.whl
}
