# Maintainer: Pooyan Khanjankhani

pkgname=hare-lsp-git
pkgver=0.3.0.r0.g386710e
pkgrel=1
pkgdesc='Language Server Protocol implementation for Hare'
arch=('x86_64')
url='https://git.sr.ht/~whynothugo/hare-lsp'
license=('LicenseRef-custom')
depends=('hare-git')
makedepends=('git' 'hare-json')
provides=('hare-lsp')
conflicts=('hare-lsp')

source=("hare-lsp::git+https://git.sr.ht/~whynothugo/hare-lsp")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/hare-lsp"

    git describe --long --tags --match 'v[0-9]*' |
        sed 's/^v//; s/-/.r/; s/-/./'
}

build() {
    cd "$srcdir/hare-lsp"

    HAREPATH=/usr/src/hare/stdlib:/usr/src/hare/third-party \
        make
}

check() {
    cd "$srcdir/hare-lsp"

    HAREPATH=/usr/src/hare/stdlib:/usr/src/hare/third-party \
        make check
}

package() {
    cd "$srcdir/hare-lsp"

    install -Dm755 hare-lsp \
        "$pkgdir/usr/bin/hare-lsp"

    install -Dm644 LICENCE \
        "$pkgdir/usr/share/licenses/$pkgname/LICENCE"
}
