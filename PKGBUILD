
# Maintainer: Levon Haykazyan <haykazyan@zoho.com>

pkgname=peachq
pkgver=0.94.20261210
pkgrel=1
pkgdesc="Open-source implementation of the q programming language"
arch=('x86_64' 'aarch64')
url="https://github.com/peachq-org/peachq"
license=('BSL-1.1')
depends=('glibc')
makedepends=('gcc' 'make')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e7325cdd5488c300082e11b1262d71601ea50e684336c9c655d4dae6bd676b08')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    make
}

check() {
    cd "$srcdir/$pkgname-$pkgver"
    printf '2+3\n' | ./q
}

package() {
    cd "$srcdir/$pkgname-$pkgver"

    install -Dm755 q "$pkgdir/usr/bin/q"

    install -Dm644 LICENSE \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    install -Dm644 NOTICE \
        "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
}

