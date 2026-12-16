# Maintainer: Arian Pieroni <rizelloyd@gmail.com>

pkgname=kryshell
pkgver=0.1.0
pkgrel=1
pkgdesc="A cross-platform shell with Bash syntax, smart completions and a POSIX mode"
arch=('x86_64' 'aarch64')
url="https://github.com/R4ZXRN3T/kryshell"
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs')
makedepends=('cargo')
optdepends=('carapace: argument completions for 1000+ commands'
            'starship: starship prompt (KRYSHELL_PROMPT=starship)')
conflicts=('kryshell-bin')
options=('!debug')
install=$pkgname.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('df4b2bf9428e6309fc3c2afb3b5673fab082775808a227767ce6cf00c81d684a')

prepare() {
	cd "$pkgname-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
	cd "$pkgname-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release
}

check() {
	cd "$pkgname-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	cargo test --frozen --release
}

package() {
	cd "$pkgname-$pkgver"
	install -Dm755 target/release/krsh -t "$pkgdir/usr/bin/"
	install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
	install -Dm644 assets/kryshell.svg "$pkgdir/usr/share/pixmaps/$pkgname.svg"
	install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
