# Maintainer: Rolv Apneseth <rolv.apneseth@gmail.com>

pkgname=rgd
pkgver=1.7.0
pkgrel=1
pkgdesc="Installed game detection utility for Linux"
arch=('x86_64' 'aarch64')
url="https://github.com/rolv-apneseth/rgd"
license=('AGPL3')
depends=(
    gcc-libs # libgcc_s.so.1
    glibc    # libc.so.6 libm.so.6
    sqlite   # libsqlite3.so.0
)
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha512sums=('352914963f80ec80fdaa4c3018e6d594db684188f77f399f81234b2e6e2ff22c9aa816cd90f6d2003b635519867fb62eaf91a36e5c6ed184518316209ffa9946')
options=(!debug !lto)

prepare() {
    cd "$pkgname-$pkgver" || exit
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname-$pkgver" || exit
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --release --frozen
}

package() {
    cd "$pkgname-$pkgver" || exit
    # Binary
    install -Dm 755 "target/release/$pkgname" -t "$pkgdir/usr/bin"
    # Readme
    install -Dm 644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
    # License
    install -Dm 644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
    # Completions
    install -Dm 644 completions/rgd.bash.in "$pkgdir/usr/share/bash-completion/completions/rgd"
    install -Dm 644 completions/rgd.zsh.in "$pkgdir/usr/share/zsh/site-functions/_rgd"
    install -Dm 644 completions/rgd.fish.in "$pkgdir/usr/share/fish/vendor_completions.d/rgd.fish"
}
