# Maintainer: lightjunction
# SPDX-License-Identifier: 0BSD
pkgname=p2mcp
pkgver=0.1.1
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
sha256sums=('645a7e8330afb034015a11bd0429833f1de6361174a01bf8215e8830b3ab29ff')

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
