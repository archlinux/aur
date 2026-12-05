
# Maintainer: Levon Haykazyan <haykazyan@zoho.com>

pkgname=peachq
pkgver=0.92.20261125
pkgrel=1
pkgdesc="Open-source implementation of the q programming language"
arch=('x86_64' 'aarch64')
url="https://github.com/peachq-org/peachq"
license=('MIT' 'Apache-2.0')
depends=('glibc')
makedepends=('gcc' 'make')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('7978643c273224cd5bde5937949fcd8df462d8b6093da2a9b23780a742c5cf64')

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

