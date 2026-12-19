# Maintainer: Nicki Krizek <nicki@isc.org>
pkgname=dnsjit
pkgver=1.7.0
pkgrel=1
pkgdesc="Engine for capturing, parsing and replaying DNS"
arch=('x86_64')
url="https://www.dns-oarc.net/tools/dnsjit"
license=('GPL-3.0-or-later')
depends=(
    'glibc'
    'gnutls'
    # not linked, but installed header dnsjit/core/channel.h includes <ck_ring.h>
    'libck'
    'libgcc'
    'libpcap'
    'lmdb'
    'luajit'
    'lz4'
    'xz'
    'zlib'
    'zstd'
    )
source=("https://www.dns-oarc.net/files/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha512sums=('43ef7895e071ab48f94cede66e698b0f17a096cdabdd9fd478999e51f3b3f8613ad850bdd0dbdc035e9ee385b7845ebabdf6e9c53c93c4ded11347b1bf266e9d')

build() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    ./configure --prefix=/usr
    make
}

check() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    make -k check
}

package() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    make DESTDIR="${pkgdir}/" install
}
