# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=livetropovhf-git
pkgver=1.7.5
pkgrel=1
pkgdesc="Live VHF/UHF tropospheric propagation for radio amateurs — by IC8TEM (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/LIVETROPOVHF"
license=('GPL3')
makedepends=('curl')
provides=('livetropovhf')
conflicts=('livetropovhf')
options=('!strip')
source=()
sha256sums=()

pkgver() {
    curl -sL "https://api.github.com/repos/ic8tem/LIVETROPOVHF/releases/latest" \
        | grep -m1 '"tag_name":' \
        | sed -E 's/.*"v?([^"]+)".*/\1/'
}

build() {
    cd "$srcdir"
    local url="https://github.com/ic8tem/LIVETROPOVHF/releases/download/v${pkgver}/livetropovhf-${pkgver}-1-${CARCH}.pkg.tar.zst"
    curl -fSL "$url" -o "livetropovhf-${pkgver}-1-${CARCH}.pkg.tar.zst"
}

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/livetropovhf-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
}
