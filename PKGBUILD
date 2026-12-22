
pkgname=rsv-bible
pkgver=1.0.0
pkgrel=1
pkgdesc="Terminal reader for the RSV Catholic Bible and Catechism"
arch=('any')
url="https://github.com/CyberDiary2/RSV"
license=('custom')
depends=('bash' 'gawk' 'python' 'tar')
makedepends=('git' 'make')
source=("git+https://github.com/CyberDiary2/RSV.git#branch=main")
sha256sums=('SKIP')

build() {
    cd "$srcdir/RSV"
    make clean
    make
}

package() {
    cd "$srcdir/RSV"
    install -Dm755 rsv "$pkgdir/usr/bin/rsv"
}
 
