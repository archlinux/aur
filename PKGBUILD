# Maintainer: Noah C (libreDucks) < noah at libeducks dot net >
pkgname=waybar-timer
pkgver=0.4
pkgrel=1
pkgdesc="A simple & customizable timer for your bar"
arch=('i686' 'x86_64' 'armv6h' 'armv7h')
url="https://github.com/jbirnick/waybar-timer"
license=('MIT')
provides=('waybar_timer')
makedepends=('cargo')
changelog='.CHANGELOG'
source=("https://github.com/jbirnick/waybar-timer/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a49bbac83b2d36c1c5a3f3aab77cc72ff3a07334bac26d698107bd82af6cc057')

prepare() {
    cd "$srcdir/$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --target host-tuple
}

build() {
    cd "$srcdir/$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --all-features
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    install -Dm 0755 "target/release/waybar_timer" -t "$pkgdir/usr/bin/"
    ln -sf "/usr/bin/waybar_timer" "$pkgdir/usr/bin/waybar-timer"
    install -Dm 0644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
    install -Dm 0644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
