# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ya-rot-git
pkgver=1.0.3
pkgrel=1
pkgdesc="Controllo del rotore d'antenna con mappa azimutale, by Costantino IC8TEM (precompiled)"
arch=('x86_64')
url="https://github.com/ic8tem/YA-ROT"
license=('GPL3')
makedepends=('curl')
provides=('ya-rot')
conflicts=('ya-rot')
options=('!strip')
source=()
sha256sums=()

pkgver() {
    curl -sL "https://api.github.com/repos/ic8tem/YA-ROT/releases/latest" \
        | grep -m1 '"tag_name":' \
        | sed -E 's/.*"v?([^"]+)".*/\1/'
}

build() {
    cd "$srcdir"
    local url="https://github.com/ic8tem/YA-ROT/releases/download/v${pkgver}/ya-rot-${pkgver}-1-${CARCH}.pkg.tar.zst"
    curl -fSL "$url" -o "ya-rot-${pkgver}-1-${CARCH}.pkg.tar.zst"
}

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-rot-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm777 "${pkgdir}/opt/YA-ROT/data"
}
