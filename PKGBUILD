# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=nbmodes-ic8tem-git
pkgver=1.10.0
pkgrel=1
pkgdesc="Modi digitali, by Costantino IC8TEM (precompiled)"
arch=('x86_64')
url="https://github.com/ic8tem/NBMODES-IC8TEM/"
license=('GPL3')
makedepends=('curl')
provides=('nbmodes-ic8tem')
conflicts=('nbmodes-ic8tem')
options=('!strip')
source=()
sha256sums=()

pkgver() {
    curl -sL "https://api.github.com/repos/ic8tem/NBMODES-IC8TEM/releases/latest" \
        | grep -m1 '"tag_name":' \
        | sed -E 's/.*"v?([^"]+)".*/\1/'
}

build() {
    cd "$srcdir"
    local url="https://github.com/ic8tem/NBMODES-IC8TEM/releases/download/v${pkgver}/nbmodes-ic8tem-${pkgver}-1-${CARCH}.pkg.tar.zst"
    curl -fSL "$url" -o "nbmodes-ic8tem-${pkgver}-1-${CARCH}.pkg.tar.zst"
}

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/nbmodes-ic8tem-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
}
