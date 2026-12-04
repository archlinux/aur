#!/usr/bin/env bash

# Maintainer: Zhaose <zhaose233@outlook.com>

pkgname=wwords
pkgver=0.15
pkgrel=1
pkgdesc="A modern Common Lisp port of Whitaker's Words: the classic Latin dictionary and morphological analysis program."
arch=("x86_64")
url="https://codeberg.org/pndmnm/wwords"
license=('MIT')
depends=('sbcl')
makedepends=('git')

options=('!strip')

source=("git+$url.git#tag=$pkgver")
sha256sums=('SKIP')

build() {
    cd "$srcdir/$pkgname"
    make
}

package() {
	cd "$srcdir/$pkgname"
    install -Dm755 ./wwords "$pkgdir/usr/bin/wwords"
}
