pkgname=python-tree-sitter
pkgver=0.27.0
pkgrel=1
pkgdesc='Python bindings to the tree-sitter parsing library'
arch=(
  'x86_64'
  'aarch64'
)
url='https://github.com/tree-sitter/py-tree-sitter'
license=('MIT')
depends=(
  'glibc'
  'python'
)
makedepends=(
  'python-build'
  'python-setuptools'
  'python-wheel'
  'python-installer'
)
source=(
  "https://pypi.io/packages/source/t/tree-sitter/tree_sitter-$pkgver.tar.gz"
  'LICENSE'
)
sha256sums=(
  '5ac47f29033af9c01b034f79f0234cde40d73a36976bce05256b3dbf05a2db4b'
  SKIP
)

build() {
  cd "$srcdir/tree_sitter-$pkgver"
  python -m build --no-isolation --wheel
}

package() {
  cd "$srcdir/tree_sitter-$pkgver"
  python -m installer "--destdir=$pkgdir" "./dist/"*".whl"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
