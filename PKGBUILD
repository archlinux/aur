# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ya-rot-git
pkgver=1.4.1
pkgrel=1
pkgdesc="Controllo del rotore d'antenna con mappa azimutale, by Costantino IC8TEM (precompiled)"
arch=('x86_64')
url="https://github.com/ic8tem/YA-ROT"
license=('GPL3')
provides=('ya-rot')
conflicts=('ya-rot')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/YA-ROT/releases/download/v${pkgver}/ya-rot-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('3ab8a714b828e0f7fc9aa77f121682095e7a4daa2a0dab46f1fe78f5f3de61d6')
noextract=("ya-rot-${pkgver}-1-x86_64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-rot-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm777 "${pkgdir}/opt/YA-ROT/data"
}
