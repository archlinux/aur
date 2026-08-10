
pkgname=ccp_tree
pkgver=1.0.0
pkgrel=1
pkgdesc="ccp: 📄 Snapshot, 📋 blueprint, 🏗️ scaffold. Instantly capture project structure & files to Markdown/.tree, then regenerate anywhere."
arch=('x86_64' 'aarch64')
url="https://github.com/AradPilevarJavid/ccp_tree"
license=('MIT')
depends=('gcc-libs')
makedepends=('cargo')

source=("$pkgname-$pkgver.tar.gz::https://github.com/AradPilevarJavid/ccp_tree/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('68b7d7451a8b3b01894a7efb5e808592ad3ed931b466f21eef7e1c3624ffa1c2')

build() {
    cd "$srcdir/$pkgname-$pkgver"

    cargo build --release --locked
    cargo build --release --locked --bin ccp-mangen
}

package() {
    cd "$srcdir/$pkgname-$pkgver"

    install -Dm755 target/release/ccp "$pkgdir/usr/bin/ccp"
    target/release/ccp-mangen "$srcdir"
    install -Dm644 "$srcdir/ccp.1" "$pkgdir/usr/share/man/man1/ccp.1"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}


