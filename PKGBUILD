# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=vhf-contest-trainer-git
pkgver=1.5.10
pkgrel=1
pkgdesc="VHF SSB contest simulator (similar to Morse Runner, but with voice audio). by Costantino IC8TEM (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/vhf-contest-trainer"
license=('GPL3')
makedepends=('curl')
provides=('vhf-contest-trainer')
conflicts=('vhf-contest-trainer')
options=('!strip')
source=()
sha256sums=()

pkgver() {
    curl -sL "https://api.github.com/repos/ic8tem/vhf-contest-trainer/releases/latest" \
        | grep -m1 '"tag_name":' \
        | sed -E 's/.*"v?([^"]+)".*/\1/'
}

build() {
    cd "$srcdir"
    local url="https://github.com/ic8tem/vhf-contest-trainer/releases/download/v${pkgver}/vhf-contest-trainer-${pkgver}-1-${CARCH}.pkg.tar.zst"
    curl -fSL "$url" -o "vhf-contest-trainer-${pkgver}-1-${CARCH}.pkg.tar.zst"
}

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/vhf-contest-trainer-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
}
