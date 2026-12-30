# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ya-histo-git
pkgver=0.6.0
pkgrel=1
pkgdesc="QSO counter and statistics from ADIF files (WSJT-X), by Costantino IC8TEM (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/YA-HISTO"
license=('GPL3')
provides=('ya-histo')
conflicts=('ya-histo')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/YA-HISTO/releases/download/v${pkgver}/ya-histo-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('606222183110e461ab648f7c12b08d83e3faa4fefeb3cd6753f951cd0260c39c')
source_aarch64=("https://github.com/ic8tem/YA-HISTO/releases/download/v${pkgver}/ya-histo-${pkgver}-1-aarch64.pkg.tar.zst")
sha256sums_aarch64=('d7bf68d61fc0453b36b317129f78a8743b57e8a38372e54af7eaff0cc8ce89b4')
noextract=("ya-histo-${pkgver}-1-x86_64.pkg.tar.zst" "ya-histo-${pkgver}-1-aarch64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-histo-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm777 "${pkgdir}/opt/YA-HISTO/data"
}
