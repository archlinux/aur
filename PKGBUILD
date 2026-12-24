# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ya-gt-git
pkgver=1.4.2
pkgrel=1
pkgdesc="YA-GT: spotting of a callsign, LoTW, QLog, and UDP decodes on a layered map. By Costantino Cerrotta, IC8TEM. (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/YA-GT"
license=('GPL3')
makedepends=('curl')
provides=('ya-gt')
conflicts=('ya-gt')
options=('!strip')
source=()
sha256sums=()

pkgver() {
    curl -sL "https://api.github.com/repos/ic8tem/YA-GT/releases/latest" \
        | grep -m1 '"tag_name":' \
        | sed -E 's/.*"v?([^"]+)".*/\1/'
}

build() {
    cd "$srcdir"
    local url="https://github.com/ic8tem/YA-GT/releases/download/v${pkgver}/ya-gt-${pkgver}-1-${CARCH}.pkg.tar.zst"
    curl -fSL "$url" -o "ya-gt-${pkgver}-1-${CARCH}.pkg.tar.zst"
}

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-gt-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm777 "${pkgdir}/opt/YA-GT/data"
}
