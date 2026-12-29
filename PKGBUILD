# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ya-rot-git
pkgver=1.1.3
pkgrel=1
pkgdesc="Controllo del rotore d'antenna con mappa azimutale, by Costantino IC8TEM (precompiled)"
arch=('x86_64')
url="https://github.com/ic8tem/YA-ROT"
license=('GPL3')
provides=('ya-rot')
conflicts=('ya-rot')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/YA-ROT/releases/download/v${pkgver}/ya-rot-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('37a64e083bec2fa5a71ed0614adeee1539dd462dcb960c1e2e9c87b111489c03')
noextract=("ya-rot-${pkgver}-1-x86_64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-rot-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm777 "${pkgdir}/opt/YA-ROT/data"
}
