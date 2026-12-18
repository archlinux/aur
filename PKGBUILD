# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ya-ms-git
pkgver=1.8.36
pkgrel=1
pkgdesc="YA-MS calculates, both in real time and as a forecast, the efficiency of meteor showers for amateur radio meteor scatter links (50–432 MHz): where the radiants are pointing, which hot spots to use, when the path performs best, and how much signal gets through. By Costantino Cerrotta, IC8TEM (precompiled)"
arch=('x86_64')
url="https://github.com/ic8tem/YA-MS"
license=('GPL3')
makedepends=('curl')
provides=('ya-ms')
conflicts=('ya-ms')
options=('!strip')
source=()
sha256sums=()

pkgver() {
    curl -sL "https://api.github.com/repos/ic8tem/YA-MS/releases/latest" \
        | grep -m1 '"tag_name":' \
        | sed -E 's/.*"v?([^"]+)".*/\1/'
}

build() {
    cd "$srcdir"
    local url="https://github.com/ic8tem/YA-MS/releases/download/v${pkgver}/ya-ms-${pkgver}-1-${CARCH}.pkg.tar.zst"
    curl -fSL "$url" -o "ya-ms-${pkgver}-1-${CARCH}.pkg.tar.zst"
}

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-ms-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm777 "${pkgdir}/opt/ya-ms/data"
}
