# Maintainer: Mattia Moffa <mattia [at] moffa [dot] xyz>

pkgname=wolfssl-all
_pkgname=${pkgname%-all}
pkgver=5.9.6
pkgrel=1
pkgdesc="Lightweight, portable, C-language-based SSL/TLS library (built with --enable-all)"
arch=(x86_64)
url="https://www.wolfssl.com/"
license=('GPL-3.0-or-later')
makedepends=(autoconf automake libtool)
provides=(wolfssl libwolfssl.so)
conflicts=(wolfssl)
source=("$_pkgname-$pkgver-stable.tar.gz::https://github.com/$_pkgname/$_pkgname/archive/refs/tags/v$pkgver-stable.tar.gz"
        "https://github.com/$_pkgname/$_pkgname/releases/download/v$pkgver-stable/$_pkgname-$pkgver-stable.tar.gz.asc")
sha512sums=('2791c9efa248b1419c5eea1e3205884b69bb4beadbb5d50bc24a11a5c46316a30371579d6ca3da18e938f091288c615ac05acabaaa4d1a3a0d96d6e0e768db8c'
            'SKIP')
b2sums=('8e1c820a1a2c8b49de469476d4b6199cedce13fce74d5b48ded685d82e09d29f058690c1d9675c0931542434ce0466b227c6aec849b01774c39d9e88278c8b0d'
        'SKIP')
validpgpkeys=(
    A2A48E7BCB96C5BECB987314EBC80E415CA29677 # wolfSSL <secure@wolfssl.com>
)

build() {
    cd "$_pkgname-$pkgver-stable"
    ./autogen.sh
    ./configure --prefix=/usr --enable-all --enable-reproducible-build
    make
}

check() {
    cd "$_pkgname-$pkgver-stable"
    WOLFSSL_EXTERNAL_TEST=0 make check
}

package() {
    cd "$_pkgname-$pkgver-stable"
    make DESTDIR="$pkgdir/" install
    install -Dm644 COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}
