# Maintainer: Andreas Wendleder <gonsolo@gmail.com>

pkgname=mill
pkgver=1.4.0
pkgrel=1
pkgdesc="A shiny new build tool for Java and Scala, designed for performance and reliability"
arch=('any')
url="https://com-lihaoyi.github.io/mill/"
license=('MIT')
depends=('bash' 'java-environment')

source=("mill-$pkgver::https://repo1.maven.org/maven2/com/lihaoyi/mill-dist/$pkgver/mill-dist-$pkgver-mill.sh")
sha512sums=('7b9606084cefce80ab77c9fbb5a7c2cdaa181580f7a2426190c9a429aa77f67e71e69f2c863a0e5d5060bd4cb05a91915ae78e14d99541ae6155e403669cefed')

prepare() {
  chmod +x "$srcdir/mill-$pkgver"
}

package() {
  install -Dm755 "$srcdir/mill-$pkgver" "$pkgdir"/usr/bin/mill
}
