# Maintainer: Nabiko02 <Lusty3418Charger1631Retold5412@proton.me>
pkgname=recway
pkgver=1.1.0
pkgrel=1
pkgdesc="Frontend for wf-recorder screen recorder"
arch=('x86_64' 'aarch64')
url="https://github.com/nabiko02/recway"
license=('MIT')
depends=('wf-recorder' 'wlr-randr')
optdepends=('slurp: region selection'
            'libpulse: audio source detection (pactl)')
makedepends=('rust')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('8de215393692eff42fa34a6e855883cb726de840cb54be1db537f872459142d7')

prepare() {
    cd "$pkgname-$pkgver"
    export CARGO_HOME="$srcdir/cargo-home"
    cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
    cd "$pkgname-$pkgver"
    export CARGO_HOME="$srcdir/cargo-home"
    cargo build --frozen --release
}

check() {
    cd "$pkgname-$pkgver"
    export CARGO_HOME="$srcdir/cargo-home"
    cargo test --frozen
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
    install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$pkgname.desktop" "$pkgdir/usr/share/applications/$pkgname.desktop"
}
