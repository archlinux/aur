# Maintainer: lalala <lalala_233@qq.com>
pkgname=python-comfyui-workflow-templates-media-assets-02
_name=${pkgname#python-}
pkgver=0.1.36
pkgrel=1
pkgdesc="Media assets bundle 02 for ComfyUI workflow templates"
arch=('any')
url="https://github.com/Comfy-Org/workflow_templates/"
license=('MIT')
depends=('python')
makedepends=(python-build python-installer python-wheel python-setuptools)
source=("https://files.pythonhosted.org/packages/source/${_name:0:1}/${_name}/${_name//-/_}-${pkgver}.tar.gz")
sha512sums=('5dfc935bf0fe97b144aa2615dbc9b40ce39845403ba3b467d6aaaf72eee1492dd91d55cc3c1e88d6c64cc0f51c07d4055597d208eab5f44d2f7fe0bedc639d93')

build() {
  cd ${_name//-/_}-${pkgver}
  python -m build --wheel --no-isolation
}

package() {
  cd ${_name//-/_}-${pkgver}
  python -m installer --destdir="$pkgdir" dist/*.whl
}
