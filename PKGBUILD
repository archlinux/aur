# Maintainer: lalala <lalala_233@qq.com>
pkgname=python-comfyui-workflow-templates-core
_name=${pkgname#python-}
pkgver=0.3.411
pkgrel=1
pkgdesc="Core helpers for ComfyUI workflow templates"
arch=('any')
url="https://github.com/Comfy-Org/workflow_templates/"
license=('MIT')
depends=('python')
makedepends=(python-build python-installer python-wheel python-setuptools)
source=("https://files.pythonhosted.org/packages/source/${_name:0:1}/${_name}/${_name//-/_}-${pkgver}.tar.gz")
sha512sums=('3c8774a196e7474ede1402d175f9d3bae058c08706d249ba40ef0b81f1f37d15e403dc519aa41ca46a7994f3410f04591af4d0809a37aefc1362d5d12e70905f')

build() {
  cd ${_name//-/_}-${pkgver}
  python -m build --wheel --no-isolation
}

package() {
  cd ${_name//-/_}-${pkgver}
  python -m installer --destdir="$pkgdir" dist/*.whl
}
