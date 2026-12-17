# Maintainer: linzhizhi <qimuzi@aliyun.com>
pkgname=bibsmith
pkgver=0.1.3
pkgrel=1
pkgdesc='Write biblatex .bbl files in Rust, without Perl or a TeX install'
arch=('x86_64')
url='https://github.com/marceanlabs/bibsmith'
license=('Apache-2.0')
depends=('gcc-libs')
makedepends=('cargo')
# makepkg injects -flto into CFLAGS; ring's C/asm objects then become GCC LTO
# bitcode that rust-lld cannot resolve (undefined ring_core_* symbols).
# The crate's own [profile.release] lto=true (LLVM LTO) still applies.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('80bdfd0e9fcae50d3b6e4a2f624d0ed4a8382b8825438a8cdd2c371a38c06fc4')
b2sums=('c50e93079ad457ed4569b70fef52e1e5855826ebb130f917a979099c8f783be97676e7e9c2ac93220ade572b3cdc7362f278fc59598b7c1c39754a82a66127ca')

prepare() {
    cd "$pkgname-$pkgver"
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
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
    export CARGO_TARGET_DIR=target
    cargo test --frozen --release --all-features
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/$pkgname"
    install -Dm0644 -t "$pkgdir/usr/share/doc/$pkgname/" README.md
    install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE
}
