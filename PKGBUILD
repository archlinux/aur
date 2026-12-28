# Maintainer: Charles Herbert Jerred III <charlesherbertjerred@gmail.com>

pkgname=muzoink-s1
pkgver=0.1.0
pkgrel=1
pkgdesc="Wavetable synthesizer written in Rust (Iced, PipeWire/CPAL, MIDI)"
arch=('x86_64')
url="https://github.com/bertjerred/Muzoink-System-1"
license=('MIT')
depends=('alsa-lib' 'gcc-libs' 'glibc' 'libpipewire')
makedepends=('cargo' 'clang')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('c04bdbe2ff0510cf54aaf84c77782d847a0cc2a0c856e2aad04844e745bee7a9')

prepare() {
    cd "Muzoink-System-1-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "Muzoink-System-1-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

check() {
    cd "Muzoink-System-1-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen
}

package() {
    cd "Muzoink-System-1-$pkgver"
    install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
