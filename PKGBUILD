# Maintainer: Cynthia Rey <cynthia+aur@cynthia.dev>
# SPDX-FileCopyrightText: Arch Linux contributors
# SPDX-License-Identifier: 0BSD

pkgname=zsh-patina
pkgver=1.13.0
pkgrel=1
pkgdesc='A blazingly fast Zsh syntax highlighter'
url='https://github.com/michel-kraemer/zsh-patina'
arch=(x86_64 armv7h aarch64 riscv64)
depends=(libgcc glibc)
makedepends=(git cargo clang)
license=('MIT')

source=("git+$url.git#tag=$pkgver")
b2sums=('b8c3cf405afebeac2473307c26835e51d694e25fd8107e082a7b82b762823bb386eb5c15e904cb874d7be96bf17caf35ffac8a13ad47a573c9876fb426af5894')

prepare() {
	cd "$pkgname"

	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
	cd "$pkgname"

	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	CC=clang CXX=clang++ cargo build --frozen --profile release-lto --bins --tests
	"./target/release-lto/$pkgname" completion > "_$pkgname"
}

check() {
	cd "$pkgname"

	export RUSTUP_TOOLCHAIN=stable
	CC=clang CXX=clang++ cargo test --frozen --profile release-lto
}

package() {
	install -Dm755 "$srcdir/$pkgname/target/release-lto/$pkgname" -t "$pkgdir/usr/bin/"
	install -Dm644 "$srcdir/$pkgname/_$pkgname" -t "$pkgdir/usr/share/zsh/site-functions/"
	install -Dm644 "$srcdir/$pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
