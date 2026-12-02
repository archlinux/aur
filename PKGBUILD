# Maintainer: Nathan Chere <aur@nathanchere.com.au>
pkgname=pacmate
pkgver=1.3.0
pkgrel=1
pkgdesc="Interactive terminal UI wrapper for pacman"
arch=('x86_64')
url="https://gitlab.com/nathanchere/pacmate"
license=('Apache-2.0')
depends=('pacman')
makedepends=('go' 'git' 'make')
optdepends=('sudo: default privilege escalation helper')
source=("pacmate::git+https://gitlab.com/nathanchere/pacmate.git#tag=v${pkgver}")
sha256sums=('408734d1ecc27cfbe0d0c5f208b66f3225cad8e02722f738f82121d02c532024')

build() {
    cd "${srcdir}/pacmate"
    make build
}

check() {
    cd "${srcdir}/pacmate"
    make test
}

package() {
    cd "${srcdir}/pacmate"
    install -Dm755 bin/pacmate "${pkgdir}/usr/bin/pacmate"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 -t "${pkgdir}/usr/share/doc/${pkgname}" README.md CHANGELOG.md
}
