# Maintainer: lightjunction
# SPDX-License-Identifier: 0BSD
pkgname=p2mcp
pkgver=0.1.16
pkgrel=1
pkgdesc='Bridge AI harness API requests to an MCP client'
arch=('x86_64' 'aarch64')
url='https://github.com/LIghtJUNction/p2mcp'
license=('MIT' 'Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('git' 'rust')
checkdepends=('python')
optdepends=('systemd: background user service')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('89d85eaad29ff63fb846097b799bb2f583a021c57db6c0f99291131b8c617ea9')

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
  cargo test --frozen --target-dir target
  python tests/smoke.py target/release/p2mcp
  python tests/gemini.py target/release/p2mcp
  python tests/profiles.py target/release/p2mcp
  python tests/install.py target/release/p2mcp
  python tests/distribution.py
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/p2mcp "$pkgdir/usr/bin/p2mcp"
  install -Dm644 contrib/p2mcp.service "$pkgdir/usr/lib/systemd/user/p2mcp.service"
  install -Dm644 p2mcp.example.toml "$pkgdir/usr/share/doc/$pkgname/p2mcp.example.toml"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 contrib/codex/LICENSE "$pkgdir/usr/share/licenses/$pkgname/codex-LICENSE"
  install -Dm644 contrib/codex/NOTICE "$pkgdir/usr/share/licenses/$pkgname/codex-NOTICE"
}
