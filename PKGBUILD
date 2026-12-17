# Maintainer: sinbud2004 <sinbud2004@gmail.com>
pkgname=lambo-movie-cut-tools
pkgver=1.0.0
pkgrel=1
pkgdesc="Minimal GTK4 video cutter: remove segments frame-accurately, burn in or rewrite SRT/VTT subtitles"
arch=('x86_64')
url="https://github.com/Paul-sinbud2004/lambo-movie-cut-tools"
license=('MIT')
depends=('gtk4' 'ffmpeg')
makedepends=('rust' 'cargo' 'pkgconf')
source=("$pkgname-$pkgver.tar.gz::https://github.com/Paul-sinbud2004/lambo-movie-cut-tools/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('5c0b46be5a1fbf99b290b26ae46a7d0e3c8d1383349c01efe58415e6edfb6630')

prepare() {
    cd "$pkgname-$pkgver"
    cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTFLAGS="-C opt-level=2"
    cargo build --release --locked --target-dir=target
}

check() {
    cd "$pkgname-$pkgver"
    cargo test --release --locked
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 "target/release/movie_cut" "$pkgdir/usr/bin/lambo-movie-cut-tools"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 README.zh-CN.md "$pkgdir/usr/share/doc/$pkgname/README.zh-CN.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 resources/lambo-movie-cut-tools.desktop "$pkgdir/usr/share/applications/lambo-movie-cut-tools.desktop"
    install -Dm644 resources/lambo-movie-cut-tools.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/lambo-movie-cut-tools.svg"
    install -Dm644 resources/lambo-movie-cut-tools.png "$pkgdir/usr/share/icons/hicolor/128x128/apps/lambo-movie-cut-tools.png"
}
