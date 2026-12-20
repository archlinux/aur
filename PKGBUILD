# Maintainer: yznnyz <yzniu1@gmail.com>
_module='onnx2pytorch'
pkgname=python-$_module
pkgver=0.6.0
pkgrel=1
pkgdesc="Library to transform onnx model to pytorch."
url="https://github.com/ToriML/onnx2pytorch"
depends=('python' 'python-pytorch' 'python-onnx' 'python-torchvision')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
license=('Apache-2.0')
arch=('any')
source=("https://files.pythonhosted.org/packages/6f/eb/a9bdc5d5f74c716c687fd66db2fa1e9095385405f1134f80eb903e9b8a9c/onnx2pytorch-${pkgver}.tar.gz")
sha256sums=('b38762a1426944e1273e808a361011358895dbe7cbd87f2d762e0f058e98afa8')

build() {
    cd "${srcdir}/${_module}-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${srcdir}/${_module}-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
}
