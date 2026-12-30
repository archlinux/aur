# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=yaec-git
pkgver=1.9.24
pkgrel=1
pkgdesc="YAEC - Yet Another EME Calc: posizione della Luna, finestre di puntamento, bilancio del collegamento EME, rumore del cielo e del Sole. By Costantino IC8TEM. (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/YAEC"
license=('GPL3')
provides=('yaec')
conflicts=('yaec')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/YAEC/releases/download/v${pkgver}/yaec-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('703df7ef2ff640fcc4baa99c23eedef55ab1ff4d87840aaa6fb0ab274c6b45c9')
source_aarch64=("https://github.com/ic8tem/YAEC/releases/download/v${pkgver}/yaec-${pkgver}-1-aarch64.pkg.tar.zst")
sha256sums_aarch64=('3c7efc7f3f8475927ca98ca85bd4172be6d7823c550ed73b9fe3ff93afb26d28')
noextract=("yaec-${pkgver}-1-x86_64.pkg.tar.zst" "yaec-${pkgver}-1-aarch64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/yaec-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
}
