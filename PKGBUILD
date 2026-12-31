# Maintainer: <reg-archlinux AT klein DOT tuxli DOT ch> 
# Contributor: Aloxaf <aloxafx@gmail.com>
# Contributor: Asuka Minato <i at asukaminato dot eu dot org>

pkgname=bkcrack-bin
pkgver=1.8.2
pkgrel=1
pkgdesc="Crack legacy zip encryption with Biham and Kocher's known plaintext attack."
arch=('x86_64')
url="https://github.com/kimci86/bkcrack"
license=('Zlib')
depends=('gcc-libs' python glibc)
provides=("bkcrack")
conflicts=("bkcrack")
source=("https://github.com/kimci86/bkcrack/releases/download/v$pkgver/bkcrack-$pkgver-Linux-$arch.tar.gz")
sha256sums=('a4fa9bd0d84da4f78a8b65c18dbbe962be61d572c59e218442bfb7a9f1260d37')

package() {
	install -vd "$pkgdir/usr/share/bkcrack"
	cp -av ./*/* "$pkgdir/usr/share/bkcrack"
	install -vDm755 "$pkgdir/usr/share/bkcrack/bkcrack" -t "$pkgdir/usr/bin/"
	install -vDm644 "$pkgdir/usr/share/bkcrack/license.txt" -t "$pkgdir/usr/share/licenses/$pkgname/"
	rm -v "$pkgdir/usr/share/bkcrack/bkcrack" "$pkgdir/usr/share/bkcrack/license.txt"
}
