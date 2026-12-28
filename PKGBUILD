# Maintainer: aik2 <code at lejun dot site>

pkgname=canvas-downloader
pkgver=0.4.2
pkgrel=2
pkgdesc='Download and organize all your course materials from Canvas LMS 📚'
arch=('x86_64')
url='https://github.com/aik2mlj/canvas-downloader'
license=('GPL-3.0-or-later')

depends=('libgcc')
makedepends=('cargo' 'git')
# aws-lc-sys: rust-lld cannot link GCC LTO objects
options=('!lto')
optdepends=(
    'bash-completion: bash completions'
    'zsh: zsh completions'
    'fish: fish completions'
)

source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('864039bc69c50549225bf71301080527e9b3e3fc41dec146c0ae94d6a4289adf')

build() {
    cd "$srcdir/canvas-downloader-$pkgver"
    export CARGO_HOME="$srcdir/cargo-home"
    export CARGO_TARGET_DIR="$srcdir/target"
    cargo build --release --locked
}

package() {
    cd "$srcdir/canvas-downloader-$pkgver"

    install -Dm755 "$CARGO_TARGET_DIR/release/canvas-downloader" "$pkgdir/usr/bin/canvas-downloader"

    # License (Arch convention)
    install -Dm644 LICENSE* "$pkgdir/usr/share/licenses/$pkgname/LICENSE" 2>/dev/null || true

    # Completions
    install -d \
        "$pkgdir/usr/share/bash-completion/completions" \
        "$pkgdir/usr/share/zsh/site-functions" \
        "$pkgdir/usr/share/fish/vendor_completions.d"

    # generate completions
    "$pkgdir/usr/bin/$pkgname" completions bash >"$pkgdir/usr/share/bash-completion/completions/$pkgname"
    "$pkgdir/usr/bin/$pkgname" completions zsh >"$pkgdir/usr/share/zsh/site-functions/_$pkgname"
    "$pkgdir/usr/bin/$pkgname" completions fish >"$pkgdir/usr/share/fish/vendor_completions.d/$pkgname.fish"
}
