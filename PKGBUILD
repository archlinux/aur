epoch=1
# Maintainer: CallMeAlphabet
pkgname=fasthex-bin
pkgver=0.6.0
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
sha256sums=('37d764acb087585f3f80f3dfe5eebc6b82fdbb41920230baf8c5c555b167dd99'
            '7330f63212a5da04dc804e6bde88cf30498ca45894d1a4817367602fb2d79317')

check() {
    cd "$srcdir"
    sha256sum -c <(sed "s/fasthex-x86_64-linux-musl/fasthex-$pkgver/" "fasthex-$pkgver.sha256")
}

package() {
    cd "$srcdir"
    install -Dm755 "fasthex-$pkgver" "$pkgdir/usr/bin/fasthex"
}
