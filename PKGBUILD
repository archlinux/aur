# Maintainer: Ishaan Jindal <ishaanjindal2006@gmail.com>
pkgname=btree
pkgver=0.1.2
pkgrel=1
pkgdesc="A tree(1) rewrite in pure Blood"
arch=('x86_64')
url="https://github.com/ishaan-jindal/btree"
license=('MIT')
makedepends=('blood-lang-bin' 'clang')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('c2171d52b11704b29b5f5d5c74faf7f1944e0c0b8bf207e0b9b7f1b923d0380a')

build() {
    cd "$pkgname-$pkgver"
    blood build btree.main -o btree
}

check() {
    cd "$pkgname-$pkgver"
    blood test
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 btree "$pkgdir/usr/bin/btree"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
