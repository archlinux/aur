# Maintainer: AlphaLynx <alphalynx at alphalynx dot dev>

pkgname=proton-pass-cli
pkgver=2.8.0
pkgrel=1
pkgdesc='A command-line interface for Proton Pass'
arch=(aarch64 x86_64)
url=https://protonpass.github.io/pass-cli
license=(GPL-3.0-or-later)
depends=(glibc libgcc sqlcipher)
makedepends=(cargo git)
source=($pkgname::git+https://github.com/protonpass/pass-cli.git#tag=$pkgver)
b2sums=('4bfdce4edf2cb5491cd0875da602997653aa2fe367da25576549762f1c4d83b976a511d884c0535df5ff7ff2d6cadf6b4f8a32f93451244ffde0ab15cd1b97f0')

prepare() {
    cd $pkgname

    sed -i '/uniffi-bindgen/d' Cargo.toml

    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --target host-tuple
}

build() {
    cd $pkgname

    export CFLAGS+=" -ffat-lto-objects"
    export CXXFLAGS+=" -ffat-lto-objects"

    export LIBSQLITE3_SYS_USE_PKG_CONFIG=1

    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export CARGO_PROFILE_RELEASE_DEBUG=true
    cargo build --frozen --release

    for sh in bash zsh fish; do
        target/release/pass-cli completions $sh > pass-cli.$sh
    done
}

check() {
    cd $pkgname
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen
}

package() {
    cd $pkgname
    install -Dm755 target/release/pass-cli -t "$pkgdir/usr/bin/"
    install -Dm644 CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname"

    install -Dm644 pass-cli.bash "$pkgdir/usr/share/bash-completion/completions/pass-cli"
    install -Dm644 pass-cli.zsh "$pkgdir/usr/share/zsh/site-functions/_pass-cli"
    install -Dm644 pass-cli.fish "$pkgdir/usr/share/fish/vendor_completions.d/pass-cli.fish"
}
