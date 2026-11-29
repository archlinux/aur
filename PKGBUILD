# Maintainer: KokaKiwi <kokakiwi+aur@kokakiwi.net>
# Co-maintainer: Kunobi Ninja <feedback@kunobi.ninja>

pkgname=kache
pkgver=2.4.0
pkgrel=1
pkgdesc='Zero-copy, content-addressed build cache for Rust, C/C++ and more'
url='https://kunobi.ninja/docs/kache'
license=('Apache-2.0')
arch=('x86_64')
depends=('libgcc')
makedepends=('cargo')
checkdepends=('git')
options=('!debug' '!lto')
source=("$pkgname-$pkgver.tar.gz::https://github.com/kunobi-ninja/kache/archive/v$pkgver.tar.gz")
sha256sums=('a04617f36fb1a1acb15c17adb9c2859c8bca8d6846a2ae0c9e74b4e8bebe4c6a')
b2sums=('73226850cf3cce0d7b2592f11fcdc01c8d88c0ebcf0d225a20da3eaac0dd13d1098d7f8f4a8d8bf570b7a4f87abab29fd1c9c57512858b9662477b8dd462956a')

export RUSTUP_TOOLCHAIN=${RUSTUP_TOOLCHAIN:-stable}
# Upstream's release profile sets lto = "fat" (OOM-kills the build); `!lto` only covers C flags.
export CARGO_PROFILE_RELEASE_LTO=thin

prepare() {
  cd "$pkgname-$pkgver"

  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"

  CARGO_TARGET_DIR=target \
    cargo build --frozen --release -p kache
}

check() {
  cd "$pkgname-$pkgver"

  CARGO_TARGET_DIR=target CARGO_NET_OFFLINE=true CARGO_PROFILE_TEST_DEBUG=0 \
    KACHE_TEST_USE_CARGO_BIN_EXE=1 RUSTC_WRAPPER= \
    ./scripts/with-test-resources.sh cargo test --frozen -p kache
}

package() {
  cd "$pkgname-$pkgver"

  install -Dm0755 -t "$pkgdir/usr/bin" \
    target/release/kache target/release/kache-engine \
    target/release/kache-clang-cl target/release/kache-cl

  local shell
  for shell in bash zsh fish elvish; do
    ./target/release/kache completions "$shell" > "kache.$shell"
  done

  install -Dm0644 kache.bash "$pkgdir/usr/share/bash-completion/completions/kache"
  install -Dm0644 kache.zsh "$pkgdir/usr/share/zsh/site-functions/_kache"
  install -Dm0644 kache.fish "$pkgdir/usr/share/fish/vendor_completions.d/kache.fish"
  install -Dm0644 kache.elvish "$pkgdir/usr/share/elvish/lib/kache.elv"

  # Keep the compiler names in sync with the upstream shim farm.
  install -d "$pkgdir/usr/lib/kache"
  local name
  for name in cc c++ gcc g++ clang clang++ cargo; do
    ln -s /usr/bin/kache "$pkgdir/usr/lib/kache/$name"
  done
  install -Dm0644 /dev/null "$pkgdir/usr/lib/kache/.kache-shims"

  install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
}
