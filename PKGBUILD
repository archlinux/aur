# Maintainer: Byeonghoon Yoo <bhyoo@bhyoo.com>

_name=tree-sitter-zig
pkgname=python-tree-sitter-zig
pkgver=2.0.0
pkgrel=1
_commit=6cf5c45cdfeaf7cb2691fb35927b4794380ae1f6
pkgdesc="Zig grammar for tree-sitter"
arch=('x86_64' 'aarch64')
url="https://github.com/tree-sitter-grammars/tree-sitter-zig"
license=('MIT')
depends=('python' 'python-tree-sitter')
makedepends=(
    'python-build'
    'python-installer'
    'python-wheel'
    'python-setuptools'
)
source=("${pkgname}-${pkgver}-${_commit}.tar.gz::https://github.com/tree-sitter-grammars/tree-sitter-zig/archive/${_commit}.tar.gz")
sha256sums=('170f6cbf950055e394527f98779a9a040d0c209e17bca230a7c9b67455295395')

build() {
    cd "${_name}-${_commit}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${_name}-${_commit}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
