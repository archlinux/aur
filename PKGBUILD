# Maintainer: Lennard Hofmann <lennard dot hofmann at web dot de>
pkgname=radius2-git
_reponame=radius2
pkgver=r320.ee755cf
pkgrel=1
pkgdesc='fast binary emulation and symbolic execution framework using radare2'
arch=('x86_64')
url="https://github.com/radareorg/$_reponame"
license=('MIT')
depends=('boolector' 'radare2' 'libgcc' 'glibc')
makedepends=('cargo' 'git')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
source=("git+$url")
sha256sums=('SKIP')

pkgver() {
	cd "$srcdir/$_reponame"
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
	cd "$srcdir/$_reponame"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target host-tuple
}

build() {
	cd "$srcdir/$_reponame"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	export BOOLECTOR_NO_VENDOR=1
	cargo build --frozen --release -p radius2
}

check() {
	cd "$srcdir/$_reponame"
	export RUSTUP_TOOLCHAIN=stable
	cargo test --frozen --workspace -- --skip btor::incremental_timeout --skip vector_tests
}


package() {
	cd "$srcdir/$_reponame"
	install -Dm755 -t "$pkgdir/usr/bin/" "target/release/radius2"
	install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
	install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md
}
