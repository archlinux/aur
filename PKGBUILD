# Maintainer: Mathieu Grenet <mathieu@mgth.fr>
#
# harlettizer — an open encoding engine for immersive audio: object masters to
# a lossless TrueHD/MLP stream carrying object metadata, or to IAMF in
# Matroska. Pure Rust, headless.
#
# Built with the `opus` feature, so `iamf --codec opus` works. From 0.2.0 the
# Opus encoder is in Rust: the binary links no libopus.

pkgname=harlettizer
pkgver=0.2.0
pkgrel=1
pkgdesc="Open encoding engine for immersive audio: object masters to TrueHD/MLP with object metadata, or IAMF"
arch=('x86_64')
url="https://github.com/harletty/harlettizer"
# The program is GPL-3.0-or-later; code ported into it keeps its own terms,
# whose notices are in LICENSES/ (Apache-2.0, BSD-3-Clause).
license=('GPL-3.0-or-later' 'Apache-2.0' 'BSD-3-Clause')
depends=('gcc-libs' 'glibc')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('4e2ce02ab816f14fcc8ee567b0d3a7b14eda54f54f127269fc4484005f63f827')

prepare() {
    cd "$pkgname-$pkgver"
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname-$pkgver"
    export CARGO_TARGET_DIR=target
    # Keep $srcdir out of the binary (panic-location paths).
    export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=src"
    cargo build --frozen --release -p hz-cli --features opus
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 target/release/harlettizer "$pkgdir/usr/bin/harlettizer"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 LICENSES/*.txt -t "$pkgdir/usr/share/licenses/$pkgname/"
}
