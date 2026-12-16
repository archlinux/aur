# Maintainer: VZstless <i [at] vzstless [dot] moe>

pkgname=stoolap
pkgver=0.5.2
pkgrel=1
pkgdesc="Modern Embedded SQL Database written in Rust"
arch=('x86_64')
url="https://github.com/stoolap/stoolap"
license=('Apache-2.0')
makedepends=('rust' 'cargo-nextest')
options=('!lto')
provides=('stoolap')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "fix-shared-memory-test.patch")
b2sums=('02f5626de602908b14573a37f831aba0d755dcef12a449a9cf58b12314b1f6703827512fce8d4eca02e77a7dc135fbc15e8387e83c8997c7e3070c8e040b6809'
        '4372564b2752b18ce9e1f54bcb4c5fa5cc5029ed6abbef59ca60768b6e2379da6e9954c271197738e79521528722452895a1b82b4704c087d1460ee3e7482e79')

prepare() {
    cd $pkgname-$pkgver
    patch -Np1 -i "$srcdir/fix-shared-memory-test.patch"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
    cd $pkgname-$pkgver
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --all-features
}

check() {
    cd $pkgname-$pkgver
    export RUSTUP_TOOLCHAIN=stable
    cargo nextest run --frozen --all-features --profile full
    cargo test --frozen --all-features --doc
}

package() {
    cd $pkgname-$pkgver
    install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/$pkgname"
    install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname/" "LICENSE"
}
