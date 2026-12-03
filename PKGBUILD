# Maintainer: LIghtJUNction (https://github.com/LIghtJUNction)
pkgname=ssmcp
pkgver=0.12.0
pkgrel=1
pkgdesc='Mount and forward local MCP services over HTTPS'
arch=('x86_64' 'aarch64')
url='https://github.com/LIghtJUNction/ssmcp'
license=('MIT')
depends=('glibc' 'libgcc_s.so')
makedepends=('cargo')
# Cargo applies Rust LTO. Avoid applying makepkg's C LTO to ring.
options=('!debug' '!lto')
source=("$url/releases/download/v$pkgver/ssmcp-$pkgver-source.tar.gz")
sha256sums=('6a1812475b5623b97f71f603f353ca593f14fe988915fd9c2a897264269a28f2')

prepare() {
  cd "$srcdir/ssmcp-$pkgver"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  cd "$srcdir/ssmcp-$pkgver"
  cargo build --frozen --release --bins --target-dir target
}

check() {
  cd "$srcdir/ssmcp-$pkgver"
  cargo test --frozen --target-dir target
}

package() {
  cd "$srcdir/ssmcp-$pkgver"
  install -Dm755 target/release/ssmcp "$pkgdir/usr/bin/ssmcp"
  install -Dm755 target/release/ssmcpd "$pkgdir/usr/bin/ssmcpd"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 -t "$pkgdir/usr/share/doc/ssmcp" README.md README.zh-CN.md
}
