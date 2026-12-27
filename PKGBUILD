# Copyright (c) 2026 Scott Shumate
# SPDX-License-Identifier: MIT

# Maintainer: Scott Shumate

# sap built from the release's source. Published to the AUR as `sap`; see
# docs/RELEASING.md.

pkgname=sap
pkgver=0.1.0
pkgrel=1
pkgdesc='Simple Audio Player: a terminal music player and library manager'
arch=('x86_64' 'aarch64')
url='https://github.com/shumatech/sap'
license=('MIT')
# SQLite and libopus are compiled in; MPRIS (zbus) and PulseAudio need no library.
depends=('alsa-lib' 'glibc' 'libgcc' 'libpipewire')
# clang for the PipeWire bindings, cmake for libopus.
makedepends=('cargo' 'clang' 'cmake')
# The release profile does its own LTO; makepkg's would put GCC LTO objects from the bundled C
# libraries before the Rust linker.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('69dc5c7b1d7bb8c2b4f4ce8086fb784cfb0df3f0924b8a806fd736203de6737e')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    # The binary and the example that writes the completions and man page, in one build.
    cargo build --frozen --release --package sap --features dist --bin sap --example dist-assets
    target/release/examples/dist-assets assets
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 target/release/sap -t "$pkgdir/usr/bin"
    install -Dm644 assets/completions/sap.bash "$pkgdir/usr/share/bash-completion/completions/sap"
    install -Dm644 assets/completions/_sap -t "$pkgdir/usr/share/zsh/site-functions"
    install -Dm644 assets/completions/sap.fish -t "$pkgdir/usr/share/fish/vendor_completions.d"
    install -Dm644 assets/man/sap.1 -t "$pkgdir/usr/share/man/man1"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
