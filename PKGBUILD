# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ya-ping-git
pkgver=0.3.1
pkgrel=1
pkgdesc="YA-PING - meteor scatter MSK144, FSK441, JTMS, ISCAT, JT6M con le previsioni di YA-MS. A cura di Costantino IC8TEM. (precompiled)"
arch=('x86_64')
url="https://github.com/ic8tem/YA-PING"
license=('GPL3')
makedepends=('curl')
provides=('ya-ping')
conflicts=('ya-ping')
options=('!strip')
source=()
sha256sums=()

pkgver() {
    curl -sL "https://api.github.com/repos/ic8tem/YA-PING/releases/latest" \
        | grep -m1 '"tag_name":' \
        | sed -E 's/.*"v?([^"]+)".*/\1/'
}

build() {
    cd "$srcdir"
    local url="https://github.com/ic8tem/YA-PING/releases/download/v${pkgver}/ya-ping-${pkgver}-1-${CARCH}.pkg.tar.zst"
    curl -fSL "$url" -o "ya-ping-${pkgver}-1-${CARCH}.pkg.tar.zst"
}

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-ping-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm777 "${pkgdir}/opt/YA-PING/data"
}
