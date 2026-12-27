# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=mcbtodo
pkgver=0.11.0
pkgrel=1
pkgdesc='Local-first task and workflow manager with command-line and terminal interfaces'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcbtodo'
license=('Apache-2.0')
depends=('glibc' 'gcc-libs' 'systemd')
makedepends=('cargo')
checkdepends=('jq')
provides=('mcbtodo-workspace-ipc-12-segments-v2.plan-set-v1.vault-v1')
# GCC LTO objects from bundled SQLite cannot be linked by Rust's LLD.
options=('!lto')
source=("$pkgname-$pkgver-source.tar.gz::$url/releases/download/v$pkgver/$pkgname-$pkgver-source.tar.gz")
sha256sums=('35e3c07816da8a60dd54d5e831d80b27a53a65915d7832490e366a056c596c29')

build() {
  # Let cc-rs select per-file optimization. A trailing -O2 overrides the
  # required -O0 for AWS-LC's jitterentropy sources.
  CFLAGS=$(sed -E 's/(^|[[:space:]])-O([0-9]+|s|z|g|fast)?\b/\1/g' <<< "$CFLAGS")
  export CFLAGS
  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/usr/src"
  cd "$srcdir/mcbtodo-$pkgver"
  cargo build --locked --release --target-dir target -p mcbtodo --bin mcbtodo
}

check() {
  cd "$srcdir/mcbtodo-$pkgver/target/release"
  [[ $(./mcbtodo --version) == "mcbtodo $pkgver" ]]
  ./mcbtodo --build-info | jq -e --arg version "$pkgver" \
    '. == {program:"mcbtodo",version:$version,workspace_ipc:12,workspace_contract:"segments-v2.plan-set-v1.vault-v1"}' >/dev/null
  ./mcbtodo serve --help >/dev/null
}

package() {
  cd "$srcdir/mcbtodo-$pkgver"
  install -Dm755 target/release/mcbtodo "$pkgdir/usr/bin/mcbtodo"
  install -Dm644 crates/platform/assets/mcbtodo-daemon.service \
    "$pkgdir/usr/lib/systemd/user/mcbtodo-daemon.service"
  install -d "$pkgdir/usr/share/doc/mcbtodo"
  printf '%s\n' "$pkgver" > "$pkgdir/usr/share/doc/mcbtodo/version"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 docs/third-party-notices.md "$pkgdir/usr/share/licenses/$pkgname/third-party-notices.md"
}
