# Maintainer: Forest Ames <fox dot ames at smallfox dot io>
pkgname=flux9s
pkgver=1.5.5
pkgrel=1
pkgdesc="A K9s-inspired terminal UI for monitoring Flux resources in real-time"
arch=('x86_64' 'aarch64')
url="https://github.com/dgunzy/flux9s"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo')
options=(!lto) # depends on `ring`, which doesn't compile with LTO
source=("$pkgname-$pkgver.tar.gz::https://github.com/dgunzy/flux9s/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('86e5e8973fd723edb39f1a3acf018ecc26d8ed3b3938042154535cfe8cfc9ae2')

prepare() {
	cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target host-tuple
}

build() {
	cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --all-features
}

check() {
	cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen --all-features
}

package() {
	cd "$pkgname-$pkgver"
	install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/$pkgname"
}
