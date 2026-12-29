# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ham-radar-git
pkgver=1.1.1
pkgrel=1
pkgdesc="Finds new amateur radio software on the web by Costantino IC8TEM (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/HAM-RADAR"
license=('GPL-3.0-only')
provides=('ham-radar')
conflicts=('ham-radar')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/HAM-RADAR/releases/download/v${pkgver}/ham-radar-${pkgver}-${pkgrel}-x86_64.pkg.tar.zst")
sha256sums_x86_64=('0f8c86d2473f5883198ba210377e40ee147accd27496e4eab3902c1a30cc85ad')
source_aarch64=("https://github.com/ic8tem/HAM-RADAR/releases/download/v${pkgver}/ham-radar-${pkgver}-${pkgrel}-aarch64.pkg.tar.zst")
sha256sums_aarch64=('645d9b2e932b94a35dc9b56f435761540848bb2b51a15a33458416a8d640a817')
noextract=("ham-radar-${pkgver}-${pkgrel}-x86_64.pkg.tar.zst" "ham-radar-${pkgver}-${pkgrel}-aarch64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ham-radar-${pkgver}-${pkgrel}-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
}
