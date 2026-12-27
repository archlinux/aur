# Copyright (c) 2026 Scott Shumate
# SPDX-License-Identifier: MIT

# Maintainer: Scott Shumate

# sap from the release tarballs that GitHub Actions builds. Published to
# the AUR as `sap-bin`; see docs/RELEASING.md.

pkgname=sap-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Simple Audio Player: a terminal music player and library manager (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/shumatech/sap'
license=('MIT')
depends=('alsa-lib' 'glibc' 'libgcc' 'libpipewire')
provides=('sap')
conflicts=('sap')
source_x86_64=("$url/releases/download/v$pkgver/sap-$pkgver-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/sap-$pkgver-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('3d1fb9fd3e4e41036238c1894cf630e27dcb41d95994cb77d97051875b2e313a')
sha256sums_aarch64=('f2cc7a74a8d5e1e676c129ac0267baf7daad21efd354670d3ae87da189ba06b5')

package() {
    cd "sap-$pkgver-$CARCH-unknown-linux-gnu"
    install -Dm755 sap -t "$pkgdir/usr/bin"
    install -Dm644 completions/sap.bash "$pkgdir/usr/share/bash-completion/completions/sap"
    install -Dm644 completions/_sap -t "$pkgdir/usr/share/zsh/site-functions"
    install -Dm644 completions/sap.fish -t "$pkgdir/usr/share/fish/vendor_completions.d"
    install -Dm644 man/sap.1 -t "$pkgdir/usr/share/man/man1"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/sap"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
