# Maintainer: lalala <lalala_233@qq.com>
pkgname=python-comfyui-workflow-templates
_name=${pkgname#python-}
pkgver=0.11.121
pkgrel=1
pkgdesc="ComfyUI workflow templates package"
arch=('any')
url="https://github.com/Comfy-Org/workflow_templates/"
license=('MIT')
depends=(
  'python'
  'python-comfyui-workflow-templates-core>=0.3.411'
  'python-comfyui-workflow-templates-json>=0.1.146'
  'python-comfyui-workflow-templates-media-api>=0.3.84'
  'python-comfyui-workflow-templates-media-assets-01>=0.1.48'
  'python-comfyui-workflow-templates-media-assets-02>=0.1.36'
  'python-comfyui-workflow-templates-media-assets-03>=0.1.4'
  'python-comfyui-workflow-templates-media-image>=0.3.160'
  'python-comfyui-workflow-templates-media-other>=0.3.229'
  'python-comfyui-workflow-templates-media-video>=0.3.101'
)
makedepends=(python-build python-installer python-wheel python-setuptools)
source=("https://files.pythonhosted.org/packages/source/${_name:0:1}/${_name}/${_name//-/_}-${pkgver}.tar.gz")
sha512sums=('4e815280d2d82285a104917db8e6b6a79ef09105b7972dc1960ea7f510fc345122e061c623bbd061d5bafa1c9e0db51114a622e4c69b0998235eecc09a4b383a')

build() {
  cd ${_name//-/_}-${pkgver}
  python -m build --wheel --no-isolation
}

package() {
  cd ${_name//-/_}-${pkgver}
  python -m installer --destdir="$pkgdir" dist/*.whl
}
