# Maintainer: Byeonghoon Yoo <bhyoo@bhyoo.com>

_name=tree-sitter-kotlin
pkgname=python-tree-sitter-kotlin
pkgver=1.2.0
pkgrel=1
_commit=96e017a752d9f75a79ee64cc8cce4f299eb7f23b
arch=('x86_64' 'aarch64')
pkgdesc="Kotlin grammar for tree-sitter"
url="https://github.com/tree-sitter-grammars/tree-sitter-kotlin"
license=('MIT')
depends=('python' 'python-tree-sitter>=0.25')
makedepends=(
    'python-build'
    'python-installer'
    'python-wheel'
    'python-setuptools'
)
source=("${pkgname}-${pkgver}-${_commit}.tar.gz::https://github.com/tree-sitter-grammars/tree-sitter-kotlin/archive/${_commit}.tar.gz")
sha256sums=('72013e334e633366657636b3159d6dea0ea68bd69cb87a36056a34247b7829e5')

build() {
    cd "${_name}-${_commit}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${_name}-${_commit}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
