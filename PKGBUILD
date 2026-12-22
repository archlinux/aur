# Maintainer: Raidriar <aur dot raidriar at pm dot me>

_pkgname=rodger
pkgname=$_pkgname-git
pkgver=0.11.1.r7.g182db2a
pkgrel=1
epoch=0
pkgdesc="A CLI Resonite mod manager"
arch=('x86_64')
url="https://codeberg.org/Raidriar/Rodger"
license=('GPL-3.0')
makedepends=('cargo' 'git')
provides=('rodger')
options=(!lto)
install="rodger.install"
source=("$pkgname::git+https://codeberg.org/Raidriar/Rodger")
sha256sums=('SKIP')

pkgver() {
	cd "$pkgname"
	git describe --long --tags --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	cd "$pkgname"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target host-tuple
}

build() {
	cd "$pkgname"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release
}

package() {
	cd "$pkgname"
	install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/$_pkgname"
	install -Dm0644 LICENSE -t "$pkgdir/usr/share/licenses/$_pkgname/"
}
