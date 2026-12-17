# Maintainer: Shin Sterneck <shinsterneck at gmail dot com>
#
# This file is part of ssh-agent-fs: https://github.com/shinsterneck/ssh-agent-fs
# Copyright 2026 Shin Sterneck. Licensed under the GNU General Public License v3.0 or later (see LICENSE).
# SPDX-License-Identifier: GPL-3.0-or-later
#
# The AUR package (https://aur.archlinux.org/packages/ssh-agent-fs): the
# binary built from a release's source, with its man page. For a new release:
# set pkgver, run `updpkgsums` and `makepkg --printsrcinfo > .SRCINFO`.

pkgname=ssh-agent-fs
pkgver=1.0.3
pkgrel=1
pkgdesc='Read-only FUSE filesystem exposing SSH agent public keys as predictable files'
arch=('x86_64' 'aarch64')
url='https://github.com/shinsterneck/ssh-agent-fs'
license=('GPL-3.0-or-later')
depends=('fuse3' 'gcc-libs' 'glibc')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::https://github.com/shinsterneck/ssh-agent-fs/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('16a51db8ea7ce795d2b07616186baba9dace94f681c0e951196769511d673f95')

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

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/ssh-agent-fs "$pkgdir/usr/bin/ssh-agent-fs"
  install -Dm644 man/ssh-agent-fs.1 "$pkgdir/usr/share/man/man1/ssh-agent-fs.1"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
