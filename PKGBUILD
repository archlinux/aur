# Maintainer: Satisfactorcraft <178649955+Satisfactorcraft@users.noreply.github.com>
pkgname=crabdrop-rs
pkgver=0.1.1
pkgrel=1
pkgdesc="Send files to a device nearby or to anyone with a code"
arch=(x86_64)
url="https://github.com/Satisfactorcraft/crabdrop"
license=(MIT)
depends=(cairo cloudflared glib2 glibc graphene gtk4 hicolor-icon-theme libgcc pango)
makedepends=(cargo cmake)
# A different program that is also called crabdrop.
conflicts=(crabdrop)
# The flags for link-time optimization break the bundled crypto library.
options=(!debug !lto)
source=("crabdrop-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('bbd2e2a6740e6fc316ff77967b01363ca0f4b74637a3f70d6f66361542562d1d')

prepare() {
    cd "crabdrop-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
    cd "crabdrop-$pkgver"
    export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

check() {
    cd "crabdrop-$pkgver"
    export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
    cargo test --frozen --release
}

package() {
    cd "crabdrop-$pkgver"
    packaging/stage.sh target/release/crabdrop "$pkgdir"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
