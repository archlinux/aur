# shellcheck shell=bash
# -*- mode: sh -*-

# Maintainer: Klaus Alexander Seiﬆrup <$(echo 0x1fd+d59decfa=40 | tr 0-9+a-f=x ka-i@p-u.l)>

_pkgname='attempt'
pkgname="$_pkgname-git"
pkgdesc='CLI tool for retrying fallible commands (development version)'
pkgver=1.1.1.r0.gf0ab781
pkgrel=1
url='https://github.com/MaxBondABE/attempt'
arch=('aarch64' 'x86_64')
license=('Unlicense')
makedepends=('cargo' 'git')
depends=('glibc' 'libgcc')
provides=("$_pkgname")
conflicts=("${provides[@]}")
source=("git+$url.git")
sha256sums=('SKIP')

prepare() {
  cd "$_pkgname"

  git clean -dfx
}

pkgver() {
  cd "$_pkgname"

  git describe --tags --long \
    | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$_pkgname"

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --release --all-features
}

package() {
  cd "$_pkgname"

  install -Dm0755 -t "$pkgdir/usr/bin" "target/release/$_pkgname"
  install -Dm0644 -t "$pkgdir/usr/share/doc/$pkgname" README.md

  cd docs/src && \
  for _dir in *; do
    test -d "$_dir" || continue
    install -Dm0644 -t "$pkgdir/usr/share/doc/$pkgname/docs/$_dir" "$_dir"/*.md
  done
  install -Dm0644 -t "$pkgdir/usr/share/doc/$pkgname/docs" ./*.md

  cd "$pkgdir/usr/share/doc" && ln -sr "$pkgname" "$_pkgname"
}

# eof
