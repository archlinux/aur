# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ya-histo-git
pkgver=0.6.1
pkgrel=1
pkgdesc="QSO counter and statistics from ADIF files (WSJT-X), by Costantino IC8TEM (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/YA-HISTO"
license=('GPL3')
provides=('ya-histo')
conflicts=('ya-histo')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/YA-HISTO/releases/download/v${pkgver}/ya-histo-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('2eb8793f3df280d5f72b4c66f6488040fc00226f340776ff8cf91df72ce305d4')
source_aarch64=("https://github.com/ic8tem/YA-HISTO/releases/download/v${pkgver}/ya-histo-${pkgver}-1-aarch64.pkg.tar.zst")
sha256sums_aarch64=('a9679f517621cd4f899d21368fe5358ef819ad934a856339ab2357196b40e5b9')
noextract=("ya-histo-${pkgver}-1-x86_64.pkg.tar.zst" "ya-histo-${pkgver}-1-aarch64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-histo-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm777 "${pkgdir}/opt/YA-HISTO/data"
}
