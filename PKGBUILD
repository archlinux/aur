# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ya-nec-git
pkgver=1.11.3
pkgrel=1
pkgdesc="Yet Another NEC hamradio antennas calculator, by Costantino IC8TEM (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/YA-NEC"
license=('GPL3')
makedepends=('curl')
provides=('ya-nec')
conflicts=('ya-nec')
options=('!strip')
source=()
sha256sums=()

pkgver() {
    curl -sL "https://api.github.com/repos/ic8tem/YA-NEC/releases/latest" \
        | grep -m1 '"tag_name":' \
        | sed -E 's/.*"v?([^"]+)".*/\1/'
}

build() {
    cd "$srcdir"
    local url="https://github.com/ic8tem/YA-NEC/releases/download/v${pkgver}/ya-nec-${pkgver}-1-${CARCH}.pkg.tar.zst"
    curl -fSL "$url" -o "ya-nec-${pkgver}-1-${CARCH}.pkg.tar.zst"
}

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-nec-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm777 "${pkgdir}/opt/YA-NEC/data"
}
