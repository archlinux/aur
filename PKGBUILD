pkgname=helix-vcs
pkgver=0.1.0
_commit=6359f4aad00e4968e2f86ebcb54e953ac59b2b18
pkgrel=2
pkgdesc="A modern version control system written in Rust"
arch=('x86_64')
options=('!lto')
url="https://github.com/amirhosseinghanipour/helix"
license=('MIT')
depends=('gcc' 'openssl' 'curl')
makedepends=('rust' 'cargo')
source=("$pkgname-$pkgver-$pkgrel.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('65d42f93c2e1bba1430ba6e447b3d692b109208944525558f547e5682f7e23ca')

build() {
  cd "$srcdir/helix-$_commit"
  cargo build --release
}

package() {
  cd "$srcdir/helix-$_commit"
  install -Dm755 "target/release/hx" "$pkgdir/usr/bin/hx"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
} 