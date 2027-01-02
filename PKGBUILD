#!/bin/sh
# Maintainer: Aidan Timson (Timmo) <aidan@timmo.dev>
pkgname=context-git
pkgver=2.0.1.r798.gfcdf0c0
pkgrel=2
pkgdesc="Standalone CLI and MCP server for deterministic repository context (git version)"
arch=('x86_64' 'aarch64')
url="https://github.com/timmo001/context"
license=('Apache-2.0')
# Blood's compiler needs AVX2 on x86_64; the built program doesn't.
makedepends=('git' 'clang>=16')
depends=('glibc' 'git')
provides=('context')
conflicts=('context' 'context-bin')
options=('!debug')
# The same release as mise.toml and blood/package.lock.
_bloodver=0.0.30
_bloodurl="https://github.com/anomalyco/blood/releases/download/v$_bloodver"
source=("$pkgname::git+https://github.com/timmo001/context.git")
# ${arch[0]} is x86_64 on every host, unlike $CARCH; namcap rejects the literal.
source_x86_64=("$_bloodurl/blood-$_bloodver-linux-${arch[0]}.tar.gz")
source_aarch64=("$_bloodurl/blood-$_bloodver-linux-arm64.tar.gz")
# Extracted in prepare(), so the toolchain's files don't spill into $srcdir.
noextract=("blood-$_bloodver-linux-${arch[0]}.tar.gz" "blood-$_bloodver-linux-arm64.tar.gz")
sha256sums=('SKIP')
sha256sums_x86_64=('634709a5df3dcea0b6922ad6d48c426cfe92987f1457c4a13e678ab4915cf1ab')
sha256sums_aarch64=('db755c912a1de54152ba1cb7bebcc0cf7266356416df4f29e650df3bae96a387')

pkgver() {
  cd "$pkgname"
  local base_version
  base_version=$(sed -n 's/^pub const VERSION: str = "\([^"]*\)"$/\1/p' blood/version.blood)
  [ -n "$base_version" ] || return 1
  printf "%s.r%s.g%s" "$base_version" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  local blood_arch="$CARCH"
  if [ "$CARCH" = aarch64 ]; then blood_arch=arm64; fi

  rm -rf blood-toolchain
  mkdir -p blood-toolchain
  tar -xzf "blood-$_bloodver-linux-$blood_arch.tar.gz" -C blood-toolchain

  cd "$pkgname/blood"
  HOME="$srcdir/blood-home" XDG_CACHE_HOME="$srcdir/blood-home/.cache" \
    "$srcdir/blood-toolchain/blood" pkg fetch
}

build() {
  cd "$pkgname/blood"
  # A generic CPU, because the built package is shared with other machines.
  HOME="$srcdir/blood-home" XDG_CACHE_HOME="$srcdir/blood-home/.cache" \
    BLOOD_CPU=generic BLOOD_NO_RELR=1 BLOOD_OBJ_CACHE=0 \
    "$srcdir/blood-toolchain/blood" build context.main -o ../dist/context --release
  cd ..
  ./dist/context completions zsh >context.zsh
  ./dist/context completions bash >context.bash
  ./dist/context completions fish >context.fish
}

package() {
  cd "$srcdir/$pkgname"
  install -Dm755 dist/context "$pkgdir/usr/bin/context"
  install -Dm644 context.zsh "$pkgdir/usr/share/zsh/site-functions/_context"
  install -Dm644 context.bash "$pkgdir/usr/share/bash-completion/completions/context"
  install -Dm644 context.fish "$pkgdir/usr/share/fish/vendor_completions.d/context.fish"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
