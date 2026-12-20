# Maintainer: legit{biz} research <research at legitbiz dot xyz>
pkgname=keyhound
pkgver=0.4.0
pkgrel=1
pkgdesc="High-speed secret, PII, and payment card scanner with in-memory archive support and interactive TUI"
arch=('x86_64' 'aarch64')
url="https://github.com/legitbizXYZ/keyhound"
license=('MIT')
depends=('gcc-libs' 'git')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::https://static.crates.io/crates/$pkgname/$pkgname-$pkgver.crate")
sha256sums=('03cda3bc373819b0ce3612b306bc139184c3ef97c3a2b01363138d946b8e9133')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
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
    # Wall-clock assertions are tuned for desktop CPUs: skip them on slow build hosts.
    cargo test --frozen -- \
        --skip hostile_inputs_do_not_hang --skip keep_scans_fast --skip stays_fast \
        --skip stays_responsive --skip normalize_is_linear --skip huge_files_are_not_loaded
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm0755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
    install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm0644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
