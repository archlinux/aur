# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=mcbtodo
pkgver=0.8.0
pkgrel=1
pkgdesc='Local-first task and workflow manager with command-line and terminal interfaces'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcbtodo'
license=('Apache-2.0')
depends=('glibc' 'gcc-libs' 'systemd')
makedepends=('cargo')
checkdepends=('jq')
provides=('mcbtodo-workspace-ipc-4')
# GCC LTO objects from bundled SQLite cannot be linked by Rust's LLD.
options=('!lto')
source=("$pkgname-$pkgver-source.tar.gz::$url/releases/download/v$pkgver/$pkgname-$pkgver-source.tar.gz")
sha256sums=('5f20b763bd9b368be8e90bc9034c4d9322f3caabbee3fd86de732313a4d5bdc6')

build() {
  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/usr/src"
  cd "$srcdir/mcbtodo-$pkgver"
  cargo build --locked --release --target-dir target -p mcbtodo --bin mcbtodo
}

check() {
  cd "$srcdir/mcbtodo-$pkgver/target/release"
  [[ $(./mcbtodo --version) == "mcbtodo $pkgver" ]]
  ./mcbtodo --build-info | jq -e --arg version "$pkgver" \
    '. == {program:"mcbtodo",version:$version,workspace_ipc:4}' >/dev/null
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
