# Maintainer: Riccardo Marotti
# Generated for a stable Slidown release; do not submit this template as-is.
pkgname=slidown
pkgver=2.1.0
pkgrel=1
pkgdesc='Native GTK4 live Markdown presentation viewer powered by Pandoc and Reveal.js'
arch=('x86_64')
url='https://github.com/riccardomarotti/slidown'
license=('GPL-3.0-only' 'MIT')
depends=('gtk4>=4.10' 'webkitgtk-6.0' 'pandoc-cli>=3.12.1' 'glibc' 'gcc-libs')
makedepends=('rust' 'pkgconf' 'desktop-file-utils')
optdepends=('chromium: export slides to PDF')
conflicts=('slidown-git')
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('a1ba0ac6b8019f1afdc80be8fe2ab7e264f204f6e63b8a269bb3b7950c069fc5')

prepare() {
    cd "$srcdir/$pkgname-$pkgver"

    rm -rf "$srcdir/reveal-runtime"
    bash packaging/prepare-reveal.sh reveal.js "$srcdir/reveal-runtime"

    export CARGO_HOME="$srcdir/cargo-home"
    cargo fetch --locked
}

build() {
    cd "$srcdir/$pkgname-$pkgver"
    export CARGO_HOME="$srcdir/cargo-home"
    cargo build --release --frozen
}

check() {
    cd "$srcdir/$pkgname-$pkgver"
    export CARGO_HOME="$srcdir/cargo-home"
    export SLIDOWN_REVEAL_DIR="$srcdir/reveal-runtime"
    cargo test --frozen --all-targets
    desktop-file-validate data/io.github.riccardomarotti.Slidown.desktop
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    install -Dm755 target/release/slidown "$pkgdir/usr/bin/slidown"
    install -Dm644 data/io.github.riccardomarotti.Slidown.desktop \
        "$pkgdir/usr/share/applications/io.github.riccardomarotti.Slidown.desktop"
    install -Dm644 icon/slidown.png "$pkgdir/usr/share/pixmaps/slidown.png"
    install -dm755 "$pkgdir/usr/share/slidown/reveal.js"
    cp -a "$srcdir/reveal-runtime/." "$pkgdir/usr/share/slidown/reveal.js/"
    install -Dm644 license.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 reveal.js/LICENSE "$pkgdir/usr/share/licenses/$pkgname/REVEAL-LICENSE"
    install -Dm644 README-v2.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
