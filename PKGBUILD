# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=yaec-git
pkgver=1.9.20
pkgrel=1
pkgdesc="YAEC - Yet Another EME Calc: posizione della Luna, finestre di puntamento, bilancio del collegamento EME, rumore del cielo e del Sole. By Costantino IC8TEM. (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/YAEC"
license=('GPL3')
makedepends=('curl')
provides=('yaec')
conflicts=('yaec')
options=('!strip')
source=()
sha256sums=()

pkgver() {
    curl -sL "https://api.github.com/repos/ic8tem/YAEC/releases/latest" \
        | grep -m1 '"tag_name":' \
        | sed -E 's/.*"v?([^"]+)".*/\1/'
}

build() {
    cd "$srcdir"
    local url="https://github.com/ic8tem/YAEC/releases/download/v${pkgver}/yaec-${pkgver}-1-${CARCH}.pkg.tar.zst"
    curl -fSL "$url" -o "yaec-${pkgver}-1-${CARCH}.pkg.tar.zst"
}

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/yaec-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
}
