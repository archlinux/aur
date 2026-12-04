# Maintainer: KokaKiwi <kokakiwi+aur@kokakiwi.net>
# Co-maintainer: Kunobi Ninja <feedback@kunobi.ninja>

pkgname=kache
pkgver=2.5.0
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
sha256sums=('1aae3ff6e843ccb072f5f5b6794609bde438d821cf9f702e404ee906be18b25e')
b2sums=('9bde5b69cb62b63d2c28ba3ffeeb5634a96c6d3521a66cf7135a7f455ebdeea13d8238b2e535713be916ec35b3aa631df260445c6ac0e58c1514087bdfac6efb')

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
