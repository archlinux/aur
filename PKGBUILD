# Maintainer: Chocobo1 <chocobo1 AT archlinux DOT net>

pkgname=tree-sitter-swift
pkgver=0.7.4
pkgrel=1
pkgdesc="Swift grammar for tree-sitter"
arch=('i686' 'x86_64')
url="https://github.com/alex-pinkus/tree-sitter-swift"
license=('MIT')
groups=('tree-sitter-grammars')
depends=('glibc')
makedepends=('nodejs' 'tree-sitter-cli')
provides=('libtree-sitter-swift.so')
options=('staticlibs')
source=("$pkgname-$pkgver-src.tar.gz::https://github.com/alex-pinkus/tree-sitter-swift/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('3e451bde981f0110cdc2028b5b4a9dd7752fe77778f1a22607ddbf752ae7efd3')


build() {
  cd "$pkgname-$pkgver"

  export PARSER_NAME="swift"

  tree-sitter generate
  CFLAGS="$CFLAGS -ffat-lto-objects" \
  make
}

check() {
  cd "$pkgname-$pkgver"

  #tree-sitter test
}

package() {
  cd "$pkgname-$pkgver"

  make DESTDIR="$pkgdir" PREFIX="/usr" install
  install -Dm644 "LICENSE" -t "$pkgdir/usr/share/licenses/tree-sitter-swift"
  install -Dm644 "README.md" -t "$pkgdir/usr/share/doc/tree-sitter-swift"

  # https://gitlab.archlinux.org/archlinux/packaging/packages/neovim/-/blob/390a730f1f0e85d48b3e49c69421cc7baeb3e00d/PKGBUILD#L74-76
  install -d "$pkgdir/usr/lib/tree_sitter"
  ln -s "/usr/lib/libtree-sitter-swift.so" "$pkgdir/usr/lib/tree_sitter/swift.so"
}
