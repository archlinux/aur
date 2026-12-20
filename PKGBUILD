# Maintainer: yznnyz <yzniu1@gmail.com>
_module='onnx2pytorch'
pkgname=python-$_module
pkgver=0.6.1
pkgrel=1
pkgdesc="Library to transform onnx model to pytorch."
url="https://github.com/ToriML/onnx2pytorch"
depends=('python' 'python-pytorch' 'python-onnx' 'python-torchvision')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
license=('Apache-2.0')
arch=('any')
source=("https://files.pythonhosted.org/packages/dc/f3/63f1b5ad4e478fd3963978eb36c0a5bb6f100960370f525921bfa92f2665/onnx2pytorch-${pkgver}.tar.gz")
sha256sums=('422194370e6b824fe3532557b6414c9ec3d73af70f4621b9c3e6ec5988fab315')

build() {
    cd "${srcdir}/${_module}-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${srcdir}/${_module}-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
}
