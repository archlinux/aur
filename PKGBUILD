# Maintainer: lalala <lalala_233@qq.com>
pkgname=python-comfyui-workflow-templates-media-assets-01
_name=${pkgname#python-}
pkgver=0.1.48
pkgrel=1
pkgdesc="Media assets bundle 01 for ComfyUI workflow templates"
arch=('any')
url="https://github.com/Comfy-Org/workflow_templates/"
license=('MIT')
depends=('python')
makedepends=(python-build python-installer python-wheel python-setuptools)
source=("https://files.pythonhosted.org/packages/source/${_name:0:1}/${_name}/${_name//-/_}-${pkgver}.tar.gz")
sha512sums=('d4197d918ec24c46dc7dbfb4936dd4732157ff6ef79925c4da3a269bd6d58c9102aae9f5d4ad0ba1b0b4954100d8f38aa7a61eeb0b2584a4b2698ea00260f5eb')

build() {
  cd ${_name//-/_}-${pkgver}
  python -m build --wheel --no-isolation
}

package() {
  cd ${_name//-/_}-${pkgver}
  python -m installer --destdir="$pkgdir" dist/*.whl
}
