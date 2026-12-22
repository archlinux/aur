# Maintainer: Wasylq <wasylq@protonmail.com>
pkgname=spolia
pkgver=0.6.0
pkgrel=1
pkgdesc='Downloads whole albums from file hosts and archives creator pages, with resume'
arch=('x86_64' 'aarch64')
url='https://github.com/Anastylosis/Spolia'
license=('GPL-3.0-only')
replaces=('msd')
depends=('glibc')
makedepends=('go>=1.26')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('8208764cb3a653dab66e7469656676596bbe8e0b5779f30b7bd8baca60606cbb')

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
