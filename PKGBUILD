# Maintainer: Ryan Petris <ryan@petris.net>

pkgname=aur-builder
pkgver=1.4.3
pkgrel=1
pkgdesc='AUR Build Helper'
url='https://github.com/ryanpetris/aur-builder'
arch=('x86_64')
license=('GPL-3.0-only')
depends=()
makedepends=(
    'go'
)
source=(
    "${pkgname}-${pkgver}.tar.gz::https://github.com/ryanpetris/${pkgname}/archive/v${pkgver}.tar.gz"
)
b2sums=(
    '31c67013f8afa3e79f8f59c71364c9b53602d9e22b3c5f59d8019fa187b6ddce56ee4404dfd9c1637ea53e52d7bf1a047aba026fc6c4d06ca354f3c0c9547e36'
)

build() {
    export GOPATH="${srcdir}/gopath"
    export CGO_CPPFLAGS="${CPPFLAGS}"
    export CGO_CFLAGS="${CFLAGS}"
    export CGO_CXXFLAGS="${CXXFLAGS}"
    export CGO_LDFLAGS="${LDFLAGS}"
    export CGO_ENABLED=1

    cd "${srcdir}/${pkgname}-${pkgver}"

    make VERSION="$pkgver" DESTDIR="$pkgdir" PREFIX="/usr" build
}

package() {
    depends+=(
        'pacman'
        'git'
        'pacdb'
    )

    cd "${srcdir}/${pkgname}-${pkgver}"

    make VERSION="$pkgver" DESTDIR="$pkgdir" PREFIX="/usr" install
    install -Dm 644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
