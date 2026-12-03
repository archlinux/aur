# Maintainer: CallMeAlphabet
pkgname=fasthex-bin
pkgver=50
pkgrel=1
pkgdesc="fasthex, a very fast hex dumper, prebuilt binary"
arch=('x86_64')
url="https://github.com/CallMeAlphabet/fasthex"
license=('Apache-2.0')
depends=('gcc-libs')
provides=('fasthex')
conflicts=('fasthex')
source=("fasthex-$pkgver::https://github.com/CallMeAlphabet/fasthex/releases/download/latest/fasthex-x86_64-linux-musl"
        "fasthex-$pkgver.sha256::https://github.com/CallMeAlphabet/fasthex/releases/download/latest/fasthex-x86_64-linux-musl.sha256")
sha256sums=('e2f9daf41f6697eebf863e719272ba053d67ea56218f663a74d96f039c96bca3'
            '6ac364d4ad2ced804f76da3f0dd4d1884747a71efa23f2db3da750c98660962b')

check() {
    cd "$srcdir"
    sha256sum -c <(sed "s/fasthex-x86_64-linux-musl/fasthex-$pkgver/" "fasthex-$pkgver.sha256")
}

package() {
    cd "$srcdir"
    install -Dm755 "fasthex-$pkgver" "$pkgdir/usr/bin/fasthex"
}
