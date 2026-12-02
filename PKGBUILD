# Maintainer: VariousTrick <wangfan00987@gmail.com>

pkgname=vtplay
pkgver=0.3.11
pkgrel=1
pkgdesc="Terminal video player in Rust & FFmpeg with Kitty, Sixel, Sextant, SRT subtitles, and .cube 3D LUT support"
arch=('x86_64' 'aarch64')
url="https://github.com/VariousTrick/vtplay"
license=('MIT')
depends=('ffmpeg' 'alsa-lib' 'libpulse' 'gcc-libs' 'glibc')
makedepends=('cargo' 'clang')
source=("$pkgname-$pkgver.tar.gz::https://github.com/VariousTrick/vtplay/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('b1475410c623e124217c964143c1a2d34f1131f7208c0c19ed7cf21cbec7edc1')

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
