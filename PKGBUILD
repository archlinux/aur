# Maintainer: lightjunction
# SPDX-License-Identifier: 0BSD
pkgname=p2mcp
pkgver=0.1.5
pkgrel=1
pkgdesc='Bridge AI harness API requests to an MCP client'
arch=('x86_64')
url='https://github.com/LIghtJUNction/p2mcp'
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('git' 'rust')
checkdepends=('python')
optdepends=('systemd: background user service')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('c17e478eb5ccead15c558da5241eb0e9b4f2b5901396602c92e6fed1a4be9e6f')

prepare() {
  cd "$pkgname-$pkgver"
  local host
  host="$(rustc -vV | sed -n 's/^host: //p')"
  cargo fetch --locked --target "$host"
}

build() {
  cd "$pkgname-$pkgver"
  cargo build --frozen --release --target-dir target
}

check() {
  cd "$pkgname-$pkgver"
  python tests/smoke.py target/release/p2mcp
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/p2mcp "$pkgdir/usr/bin/p2mcp"
  install -Dm644 contrib/p2mcp.service "$pkgdir/usr/lib/systemd/user/p2mcp.service"
  install -Dm644 p2mcp.example.toml "$pkgdir/usr/share/doc/$pkgname/p2mcp.example.toml"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
