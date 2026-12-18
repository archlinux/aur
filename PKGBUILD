# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=e-layer-analyzer-git
pkgver=0.8.2
pkgrel=1
pkgdesc="E-LAYER ANALYZER analisi dei modi di propagazione dello strato E (E-sporadico, F.A.I., meteor scatter con YA-MS, aurora).A cura di Costantino IC8TEM. (precompiled)"
arch=('x86_64')
url="https://github.com/ic8tem/E-LAYER-ANALYZER"
license=('GPL3')
makedepends=('curl')
provides=('e-layer-analyzer')
conflicts=('e-layer-analyzer')
options=('!strip')
source=()
sha256sums=()

pkgver() {
    curl -sL "https://api.github.com/repos/ic8tem/E-LAYER-ANALYZER/releases/latest" \
        | grep -m1 '"tag_name":' \
        | sed -E 's/.*"v?([^"]+)".*/\1/'
}

build() {
    cd "$srcdir"
    local url="https://github.com/ic8tem/E-LAYER-ANALYZER/releases/download/v${pkgver}/e-layer-analyzer-${pkgver}-1-${CARCH}.pkg.tar.zst"
    curl -fSL "$url" -o "e-layer-analyzer-${pkgver}-1-${CARCH}.pkg.tar.zst"
}

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/e-layer-analyzer-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm777 "${pkgdir}/opt/e-layer-analyzer/data"
}
