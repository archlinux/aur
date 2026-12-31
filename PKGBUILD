# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=nbmodes-ic8tem-git
pkgver=1.18.0
pkgrel=1
pkgdesc="Modi digitali, by Costantino IC8TEM (precompiled)"
arch=('x86_64')
url="https://github.com/ic8tem/NBMODES-IC8TEM/"
license=('GPL3')
provides=('nbmodes-ic8tem')
conflicts=('nbmodes-ic8tem')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/NBMODES-IC8TEM/releases/download/v${pkgver}/nbmodes-ic8tem-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('0a7eac2003dd4fde6d88f39f45144d12f0825c03408677281b28c1a3572425bc')
noextract=("nbmodes-ic8tem-${pkgver}-1-x86_64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/nbmodes-ic8tem-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
}
