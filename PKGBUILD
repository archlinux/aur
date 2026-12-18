# Maintainer: Wasylq <wasylq@protonmail.com>
pkgname=spolia
pkgver=0.5.0
pkgrel=1
pkgdesc='Downloads whole albums from file hosts and archives creator pages, with resume'
arch=('x86_64' 'aarch64')
url='https://github.com/Anastylosis/Spolia'
license=('GPL-3.0-only')
replaces=('msd')
depends=('glibc')
makedepends=('go>=1.26')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('d210b044837aed4fe9b40c46fdc2c018282cee444d47e8895986b19216561fd4')

build() {
    cd "Spolia-${pkgver}"
    export CGO_ENABLED=0
    go build \
        -ldflags "-s -w -X main.version=v${pkgver} -X main.commit=aur -X main.date=$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
        -o "${pkgname}" ./cmd/spolia/
}

package() {
    cd "Spolia-${pkgver}"
    install -Dm755 "${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
}
