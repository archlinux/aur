# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ip-desk-ctrl-git
pkgver=0.6.7
pkgrel=1
pkgdesc="Encrypted, multi-platform remote desktop. Each PC acts as both a host (it can be accessed and controlled) and a viewer (it can access and control others). By IC8TEM Costantino (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/IP-DESK-CTRL"
license=('GPL3')
makedepends=('curl')
provides=('ip-desk-ctrl')
conflicts=('ip-desk-ctrl')
options=('!strip')
source=()
sha256sums=()

pkgver() {
    curl -sL "https://api.github.com/repos/ic8tem/IP-DESK-CTRL/releases/latest" \
        | grep -m1 '"tag_name":' \
        | sed -E 's/.*"v?([^"]+)".*/\1/'
}

build() {
    cd "$srcdir"
    local url="https://github.com/ic8tem/IP-DESK-CTRL/releases/download/v${pkgver}/ip-desk-ctrl-${pkgver}-1-${CARCH}.pkg.tar.zst"
    curl -fSL "$url" -o "ip-desk-ctrl-${pkgver}-1-${CARCH}.pkg.tar.zst"
}

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ip-desk-ctrl-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
}
