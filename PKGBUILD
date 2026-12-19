# Maintainer: Ingmar Steen <iksteen at gmail dot com>

pkgname=dnsink
# The version as upstream tags it. pkgver can't have a hyphen; without it,
# pacman still sorts 0.2.0dev.1 before 0.2.0rc.2 before 0.2.0.
_pkgver=0.2.0
pkgver=${_pkgver/-/}
pkgrel=1
pkgdesc='Caching, recursive DNS resolver with DNSSEC, encrypted DNS, local names and ad blocking'
arch=(x86_64 aarch64)
url='https://github.com/iksteen/dnsink'
license=(MIT)
depends=(glibc libgcc)
makedepends=(cargo)
backup=(etc/dnsink/dnsink.toml)
# GCC's LTO objects of the bundled C code (aws-lc, mimalloc) can't be linked
# by rustc. Rust's own LTO is still on.
options=(!lto)
source=("$pkgname-$_pkgver.tar.gz::$url/archive/refs/tags/v$_pkgver.tar.gz")
sha256sums=('70edc875b0afb7c5e0a087acd74ecfdd76d2b7375eb3b9f6f4d1eb82241a5f4d')

prepare() {
  cd "$pkgname-$_pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple

  # The service makes this directory. Using it keeps the cache and the
  # blocklists across restarts.
  sed 's|^# \(dir = "/var/cache/dnsink"\)$|\1|' dnsink.example.toml >dnsink.toml
  grep -q '^dir = ' dnsink.toml
  sed -i 's|/usr/local/bin/|/usr/bin/|' dist/dnsink.service
}

build() {
  cd "$pkgname-$_pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # Not --all-features: the only one is for the tests.
  cargo build --frozen --release
}

check() {
  cd "$pkgname-$_pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen
  target/release/dnsink -c dnsink.toml --check
}

package() {
  cd "$pkgname-$_pkgver"
  install -Dm755 target/release/dnsink -t "$pkgdir/usr/bin/"
  install -Dm644 dist/dnsink.service -t "$pkgdir/usr/lib/systemd/system/"
  install -Dm644 dnsink.toml -t "$pkgdir/etc/dnsink/"
  install -Dm644 README.md dnsink.example.toml -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
