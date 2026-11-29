# Maintainer: lalala <lalala_233@qq.com>
pkgname=python-comfyui-workflow-templates-json
_name=${pkgname#python-}
pkgver=0.1.146
pkgrel=1
pkgdesc="Workflow template JSON definitions for ComfyUI"
arch=('any')
url="https://github.com/Comfy-Org/workflow_templates/"
license=('MIT')
depends=('python')
makedepends=(python-build python-installer python-wheel python-setuptools)
source=("https://files.pythonhosted.org/packages/source/${_name:0:1}/${_name}/${_name//-/_}-${pkgver}.tar.gz")
sha512sums=('1a91a3368ce30459a12adf29ce5b64f4c00fb7837553630cf9c6ede331404aebd8f52b454686f929ec23ae14bdfb2f738c7f30eb27be59c0492e723f1ba6a715')

build() {
  cd ${_name//-/_}-${pkgver}
  python -m build --wheel --no-isolation
}

package() {
  cd ${_name//-/_}-${pkgver}
  python -m installer --destdir="$pkgdir" dist/*.whl
}
