# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ya-contest-git
pkgver=0.9.3
pkgrel=1
pkgdesc="Logger for HF and VHF contests, multi-platform. A single window that adapts to the screen. by Costantino IC8TEM (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/YA-CONTEST"
license=('GPL-3.0-only')
provides=('ya-contest')
conflicts=('ya-contest')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/YA-CONTEST/releases/download/v${pkgver}/ya-contest-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('772a99533715fccdde1aea0f0b7ef45767875a76448c43ca37d0aafc7370b170')
source_aarch64=("https://github.com/ic8tem/YA-CONTEST/releases/download/v${pkgver}/ya-contest-${pkgver}-1-aarch64.pkg.tar.zst")
sha256sums_aarch64=('a4faad25597faf306c7a28daf8050ad511917aa9c91f56e7420f7b243c109dd8')
noextract=("ya-contest-${pkgver}-1-x86_64.pkg.tar.zst" "ya-contest-${pkgver}-1-aarch64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-contest-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm1777 "${pkgdir}/opt/ya-contest/data"
}
