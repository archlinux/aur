# Maintainer: Shisones <shisones745@proton.me>

pkgname=waka
pkgver=0.2.0
pkgrel=1
pkgdesc="A front-end for libalpm, inspired by nala"
url="https://github.com/Shisones/Waka"
license=('GPL-3.0-only')
arch=('x86_64')
options=('!debug' '!lto')
makedepends=('cargo')
depends=('glibc' 'gcc-libs' 'pacman')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('1ffa4f359271211a7d130964a439e8c25ef2440447cde136edc541287c587514')

prepare() {
    export RUSTUP_TOOLCHAIN=stable
    cd "$srcdir/Waka-$pkgver"
    cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export WAKA_GEN_DIR="$srcdir/Waka-$pkgver/target/assets"
    cd "$srcdir/Waka-$pkgver"
    cargo build --frozen --release --all-features
}

check() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cd "$srcdir/Waka-$pkgver"
    cargo test --frozen --all-features
}

package() {
    cd "$srcdir/Waka-$pkgver"
    install -Dm755 -t "$pkgdir/usr/bin" "target/release/$pkgname"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 target/assets/waka.bash "$pkgdir/usr/share/bash-completion/completions/waka"
    install -Dm644 target/assets/_waka "$pkgdir/usr/share/zsh/site-functions/_waka"
    install -Dm644 target/assets/waka.fish "$pkgdir/usr/share/fish/vendor_completions.d/waka.fish"
    install -Dm644 target/assets/waka.1 "$pkgdir/usr/share/man/man1/waka.1"
}
