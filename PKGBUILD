# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ip-trx-ctrl-git
pkgver=0.5.4
pkgrel=1
pkgdesc="IP-TRX-CTRL the remote-controlled radio over the internet: audio, CAT, PTT, keyer, and CW, end-to-end encrypted.
By Costantino IC8TEM (precompiled)"
arch=('x86_64')
url="https://github.com/ic8tem/IP-TRX-CTRL"
license=('GPL3')
makedepends=('curl')
provides=('ip-trx-ctrl')
conflicts=('ip-trx-ctrl')
options=('!strip')
source=()
sha256sums=()

pkgver() {
    curl -sL "https://api.github.com/repos/ic8tem/IP-TRX-CTRL/releases/latest" \
        | grep -m1 '"tag_name":' \
        | sed -E 's/.*"v?([^"]+)".*/\1/'
}

build() {
    cd "$srcdir"
    local url="https://github.com/ic8tem/IP-TRX-CTRL/releases/download/v${pkgver}/ip-trx-ctrl-${pkgver}-1-${CARCH}.pkg.tar.zst"
    curl -fSL "$url" -o "ip-trx-ctrl-${pkgver}-1-${CARCH}.pkg.tar.zst"
}

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ip-trx-ctrl-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
}
