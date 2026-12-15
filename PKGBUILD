# Maintainer: Shisones <shisones745@proton.me>

pkgname=waka
pkgver=0.1.8
pkgrel=1
pkgdesc="A front-end for libalpm, inspired by nala"
url="https://github.com/Shisones/Waka"
license=('GPL-3.0-only')
arch=('x86_64')
options=('!debug')
makedepends=('cargo')
depends=('glibc' 'gcc-libs' 'pacman')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('64e451b5fc0c45ed0cb6b86347a7db6018f7ac7d83057aeaaf4999484de4f93a')

prepare() {
    export RUSTUP_TOOLCHAIN=stable
    cd "$srcdir"
    mv "Waka-$pkgver" "$pkgname-$pkgver"
    cd "$srcdir/$pkgname-$pkgver"
    cargo fetch --locked
}

build() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export WAKA_GEN_DIR="$srcdir/$pkgname-$pkgver/target/assets"
    cd "$srcdir/$pkgname-$pkgver"
    cargo build --frozen --release --all-features
}

check() {
    export RUSTUP_TOOLCHAIN=stable
    cd "$srcdir/$pkgname-$pkgver"
    cargo test --frozen --all-features
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    install -Dm755 -t "$pkgdir/usr/bin" "target/release/$pkgname"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 target/assets/waka.bash "$pkgdir/usr/share/bash-completion/completions/waka"
    install -Dm644 target/assets/_waka "$pkgdir/usr/share/zsh/site-functions/_waka"
    install -Dm644 target/assets/waka.fish "$pkgdir/usr/share/fish/vendor_completions.d/waka.fish"
    install -Dm644 target/assets/waka.1 "$pkgdir/usr/share/man/man1/waka.1"
}
