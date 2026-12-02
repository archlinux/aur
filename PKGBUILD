# Maintainer: VariousTrick <wangfan00987@gmail.com>

pkgname=vtplay
pkgver=0.3.12
pkgrel=1
pkgdesc="Terminal video player in Rust & FFmpeg with Kitty, Sixel, Sextant, SRT subtitles, and .cube 3D LUT support"
arch=('x86_64' 'aarch64')
url="https://github.com/VariousTrick/vtplay"
license=('MIT')
depends=('ffmpeg' 'alsa-lib' 'libpulse' 'gcc-libs' 'glibc')
makedepends=('cargo' 'clang')
source=("$pkgname-$pkgver.tar.gz::https://github.com/VariousTrick/vtplay/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('ee7dd41eea5bc6ad8a3328bfadf88e400c8c06faa55c73151c0e2adbfff60aea')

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

package() {
    cd "$pkgname-$pkgver"
    install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/$pkgname"
    install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm0644 README.md CLI.md KEYBINDINGS.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
