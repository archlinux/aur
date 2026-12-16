# Maintainer: Cheek <81954613+milkyicedtea at users dot noreply dot github dot com>
# Published to the AUR by .github/workflows/aur.yml.
pkgname=jb-vmoptions-helper
pkgver=0.1.1
pkgrel=1
pkgdesc="TUI and CLI for managing JetBrains IDE .vmoptions files"
arch=('x86_64' 'aarch64')
url="https://github.com/milkyicedtea/jb-vmoptions-helper"
license=('MIT')
depends=('glibc')
makedepends=('cargo' 'rust')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('6235d87396f7fb120838d10e72f8cc6f0f45dfbf348872e098e676eb84368a2a')

prepare() {
    export CARGO_HOME="$srcdir/cargo-home"
    cd "$pkgname-$pkgver"
    cargo fetch --locked
}

build() {
    export CARGO_HOME="$srcdir/cargo-home"
    cd "$pkgname-$pkgver"
    cargo build --frozen --release
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

# vim: set ft=sh:
