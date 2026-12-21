# Maintainer: Tércio Martins <echo dGVyY2lvd2VuZGVsQGdtYWlsLmNvbQo= | base64 -d>

pkgname=biplan
_pkgname=${pkgname^^}
pkgver='CR.1.1'
pkgrel=1
arch=('x86_64')
pkgdesc="Interpreted language designed for microcontrollers and real-time operating systems"
url="https://github.com/gioblu/BIPLAN"
license=('AGPL-3.0-only')
makedepends=('curl' 'jq')
source=("$_pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
b2sums=('f5827137b9f76a21ed61acb32580dae6ea2a5b9ba534bf157dcc7c12180fec34e71bba3a723d6fb924fc8b2544947a15744ac6d75119095f1ac5f852ba9c0b40')

build() {
  cd "$_pkgname-$pkgver/examples/LINUX/biplan-interpreter"
  make fast
}

package() {
  cd "$_pkgname-$pkgver/examples/LINUX/biplan-interpreter"

  install -d "$pkgdir/usr/bin"
  mv biplan "$pkgdir/usr/bin/biplan"

  cd "$srcdir/$_pkgname-$pkgver"

  install -d "$pkgdir/usr/share/$pkgname"
  cp -dr --no-preserve=ownership src/ \
        "$pkgdir/usr/share/$pkgname/src"
  cp -dr --no-preserve=ownership examples/ \
        "$pkgdir/usr/share/$pkgname/examples"

  install -d "$pkgdir/usr/share/doc"
  cp -dr --no-preserve=ownership documentation/ \
        "$pkgdir/usr/share/doc/$pkgname"
}
