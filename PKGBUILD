# Maintainer: Trumpetrespas <email [at] trumpetrespas [dot] com>
pkgbase=tree-sitter-d2
pkgname=(tree-sitter-d2 neovim-queries-d2)
pkgver=0.7.2
pkgrel=2
epoch=
pkgdesc="Tree Sitter grammar for d2lang"
arch=("x86_64")
url="https://github.com/ravsii/tree-sitter-d2"
license=('MIT')
groups=()
depends=("glibc" "tree-sitter")
makedepends=(tree-sitter-cli)
checkdepends=(tree-sitter-cli)
optdepends=()
#provides=("lib$pkgname.so")
conflicts=()
replaces=()
backup=()
options=()
install=
changelog=
source=("$pkgbase-$pkgver.tar.gz::https://github.com/ravsii/${pkgbase}/archive/refs/tags/v${pkgver}.tar.gz")
noextract=()
sha256sums=('7df50a08ca19b20ee11843b1842b615f3a907182f7e38a5b2ff73e85260ab8bd')
validpgpkeys=()

prepare() {
	cd "$pkgbase-$pkgver"
	tree-sitter generate grammar.js
	tree-sitter generate src/grammar.json
}

build() {
	cd "$pkgbase-$pkgver"

	tree-sitter build --output lib$pkgbase.so
}

check() {
	cd "$pkgbase-$pkgver"
	tree-sitter test
}

package_tree-sitter-d2() {
	install -d "$pkgdir"/usr/lib/tree_sitter

	ln -s /usr/lib/lib$pkgbase.so\
		"$pkgdir"/usr/lib/tree_sitter/${pkgbase#tree-sitter-}.so

	cd $pkgbase-$pkgver
	install -Dm755 -t "$pkgdir"/usr/lib/ lib$pkgbase.so
	install -Dm644 -t "$pkgdir"/usr/share/licenses/$pkgbase LICENSE
	install -Dm644 -t "$pkgdir"/usr/share/tree-sitter/queries/d2 queries/*.scm
}


package_neovim-queries-d2() {
	install -d "$pkgdir"/usr/share/nvim/runtime/queries/d2

	cd $pkgbase-$pkgver
	install -Dm644 -t "$pkgdir"/usr/share/nvim/runtime/queries/d2 queries/*.scm
}
