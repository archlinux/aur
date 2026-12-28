# Maintainer: Benigno B. Junior <benignobjunior@gmail.com>
# Contributor: Tim Visee <tim@visee.me>

pkgname=ffsend
pkgver=0.2.77
pkgrel=2
pkgdesc="Easily and securely share files from the command line. A Send client."
url="https://gitlab.com/timvisee/ffsend"
license=('GPL-3.0-or-later')
source=("https://gitlab.com/timvisee/ffsend/-/archive/v$pkgver/$pkgname-v$pkgver.tar.gz")
sha256sums=('c9f94dc548339f516d93ffaa40e305c926cddc4cc0a548e1c13b0ad7a6fecd8d')
arch=('x86_64' 'i686')
depends=('ca-certificates' 'glibc' 'libgcc' 'openssl')
makedepends=('cargo' 'cmake')
optdepends=('xclip: clipboard support')
options=(!lto)

prepare() {
    cd "$pkgname-v$pkgver"
    # Upstream's Cargo.lock pins versions that fail with OpenSSL 4 and current Rust.
    # Drop these once a new ffsend release updates them.
    cargo update -p openssl-sys --precise 0.9.119
    cargo update -p openssl --precise 0.10.82
    cargo update -p traitobject --precise 0.1.1
    cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
    cd "$pkgname-v$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

check() {
    cd "$pkgname-v$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen
}

package() {
    cd "$pkgname-v$pkgver"

    install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"

    # Shell completions
    install -Dm644 "contrib/completions/ffsend.bash" "$pkgdir/usr/share/bash-completion/completions/ffsend"
    install -Dm644 "contrib/completions/_ffsend" "$pkgdir/usr/share/zsh/site-functions/_ffsend"
    install -Dm644 "contrib/completions/ffsend.fish" "$pkgdir/usr/share/fish/vendor_completions.d/ffsend.fish"

    # Documentation
    install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/ffsend/LICENSE"
    install -Dm644 "README.md" "$pkgdir/usr/share/doc/ffsend/README.md"
}
