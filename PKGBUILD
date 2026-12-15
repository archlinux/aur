# Contributor: IC8TEM
# Maintainer: Simona Pisano <simona.pisano.70@gmail.com> IU5HIU
pkgname=ya-histo-git
pkgver=0.4.0
pkgrel=2
pkgdesc="QSO counter and statistics from ADIF files (WSJT-X), by Costantino IC8TEM (precompiled)"
arch=('x86_64')
url="https://github.com/ic8tem/YA-HISTO"
license=('GPL3')
depends=()
makedepends=('curl')
provides=('ya-histo')
conflicts=('ya-histo')
options=('!strip')
source=()
sha256sums=()

pkgver() {
    curl -sL "https://api.github.com/repos/ic8tem/YA-HISTO/releases/latest" \
        | grep -m1 '"tag_name":' \
        | sed -E 's/.*"v?([^"]+)".*/\1/'
}

build() {
    cd "$srcdir"
    local url="https://github.com/ic8tem/YA-HISTO/releases/download/v${pkgver}/ya-histo-${pkgver}-1-x86_64.pkg.tar.zst"
    curl -fSL "$url" -o "ya-histo-${pkgver}-1-x86_64.pkg.tar.zst"
}

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-histo-${pkgver}-1-x86_64.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"

    # Crea direttamente la directory dati nel pacchetto con i permessi richiesti
    install -dm777 "${pkgdir}/opt/YA-HISTO/data"
}

