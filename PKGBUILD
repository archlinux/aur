# Maintainer: Ry2X <45420571+ry2x@users.noreply.github.com>

pkgname=par_tui
pkgver=0.2.1
pkgrel=1
pkgdesc="Terminal interface for Arch Linux updates with selective package exclusion"
arch=('x86_64')
url="https://github.com/ry2x/par_tui"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc' 'pacman' 'pacman-contrib' 'paru' 'sudo' 'which')
makedepends=('rust' 'cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('88e60490320dcd0b690ae42f47da737a7a7f891e2351aa664f8815e3dcbd64f2')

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
    export CARGO_TARGET_DIR=target
    cargo test --frozen --release
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
    install -Dm644 LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
}
