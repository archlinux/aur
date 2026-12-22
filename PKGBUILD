# Maintainer: allthemalware <lordwhyte at gmail dot com>
pkgname=minerva-fm
pkgver=0.2.0
pkgrel=1
pkgdesc="Retro video game music radio for your terminal (SPC, VGM, NSF, SID, MOD, and more)"
arch=('x86_64' 'aarch64')
url="https://github.com/allthemalware/MiNERVA-FM-Term"
license=('MIT' 'LGPL-2.1-or-later' 'GPL-2.0-or-later')
depends=('glibc' 'libgcc' 'libstdc++' 'alsa-lib' 'libopenmpt' 'libsidplayfp')
makedepends=('cargo')
# makepkg's -flto=auto puts GCC LTO bytecode in the vendored C++ static lib,
# which the Rust linker cannot read; Rust-side LTO still applies via Cargo.
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
# Pinned only once the tag is on GitHub (its tarball embeds this file, so the
# sum cannot live in the tagged commit): updpkgsums && makepkg --printsrcinfo > .SRCINFO
sha256sums=('74aed66c640f2edfd3bb984f6d1e4d5635e63cb9f9f4e6c2c1b0e6a4c3a4d08e')

prepare() {
  cd "MiNERVA-FM-Term-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "MiNERVA-FM-Term-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
  mkdir -p completions
  local shell
  for shell in bash zsh fish; do
    "target/release/$pkgname" --completions "$shell" > "completions/$pkgname.$shell"
  done
}

check() {
  cd "MiNERVA-FM-Term-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --release
}

package() {
  cd "MiNERVA-FM-Term-$pkgver"
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 LICENSES/GME-license.txt \
    "$pkgdir/usr/share/licenses/$pkgname/GME-license.txt"
  install -Dm644 LICENSES/emu2413-LICENSE.txt \
    "$pkgdir/usr/share/licenses/$pkgname/emu2413-LICENSE.txt"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "completions/$pkgname.bash" \
    "$pkgdir/usr/share/bash-completion/completions/$pkgname"
  install -Dm644 "completions/$pkgname.zsh" \
    "$pkgdir/usr/share/zsh/site-functions/_$pkgname"
  install -Dm644 "completions/$pkgname.fish" \
    "$pkgdir/usr/share/fish/vendor_completions.d/$pkgname.fish"
}
