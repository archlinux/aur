# Maintainer: Byeonghoon Yoo <bhyoo@bhyoo.com>

_name=tree-sitter-swift
pkgname=python-tree-sitter-swift
pkgver=0.7.8
pkgrel=1
pkgdesc="Swift grammar for tree-sitter"
arch=('x86_64' 'aarch64')
url="https://github.com/alex-pinkus/tree-sitter-swift"
license=('MIT')
depends=('python' 'python-tree-sitter>=0.25')
makedepends=(
    'python-build'
    'python-installer'
    'python-wheel'
    'python-setuptools'
)
source=("${pkgname}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/${_name::1}/${_name//-/_}/${_name//-/_}-${pkgver}.tar.gz")
sha256sums=('ff1d7f46cb0d3218bbad18b1d33f162d621de7e0857e4579c33461198b8f3989')

build() {
    cd "${_name//-/_}-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${_name//-/_}-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
