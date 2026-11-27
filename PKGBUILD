# Maintainer: Luis Martinez <luis dot martinez at disroot dot org>
# Contributor: hanchain <85230240+HanchaiN@users.noreply.github.com>

pkgname=lyrical
pkgver=0.5.1
pkgrel=1
pkgdesc='Simple lyrics program for waybar and others'
arch=(x86_64)
url='https://github.com/tblelrd/lyrical'
license=(GPL-3.0-or-later)
depends=(dbus libgcc openssl)
makedepends=(cargo)
source=("$pkgname-$pkgver.tar.gz::https://static.crates.io/crates/$pkgname/$pkgname-$pkgver.crate")
sha256sums=('c40d6bd42d6781fbb9beb1944e309eb29140e568d2edf25fb2c727ef15738251')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target host-tuple
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export OPENSSL_NO_VENDOR=1
    cargo build --frozen --release --all-features
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 target/release/lyrical -t "$pkgdir/usr/bin/"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
