# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ya-prop-git
pkgver=1.3.2
pkgrel=1
pkgdesc="HF propagation from your station, on a map, up to 50 MHz. By Costantino Cerrotta IC8TEM (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/YA-PROP"
license=('GPL3')
provides=('ya-prop')
conflicts=('ya-prop')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/YA-PROP/releases/download/v${pkgver}/ya-prop-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('8bbcd055785da5c4479b5e923cee9a2b1ec6834e1b9bbd3bf8c3d2e32f4074e5')
source_aarch64=("https://github.com/ic8tem/YA-PROP/releases/download/v${pkgver}/ya-prop-${pkgver}-1-aarch64.pkg.tar.zst")
sha256sums_aarch64=('6f20aaa3a36e327edaeb3febbb6cf8825da51f2154dbea96454b04bc4422b8e5')
noextract=("ya-prop-${pkgver}-1-x86_64.pkg.tar.zst" "ya-prop-${pkgver}-1-aarch64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-prop-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm777 "${pkgdir}/opt/YA-PROP/data"
}
