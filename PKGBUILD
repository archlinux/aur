# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ya-nec-git
pkgver=1.14.0
pkgrel=1
pkgdesc="Yet Another NEC hamradio antennas calculator, by Costantino IC8TEM (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/YA-NEC"
license=('GPL3')
provides=('ya-nec')
conflicts=('ya-nec')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/YA-NEC/releases/download/v${pkgver}/ya-nec-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('0ee54d000b34c067ca079460e40518aa3c0ea74b5f3896ee47e4ae0e58e4b095')
source_aarch64=("https://github.com/ic8tem/YA-NEC/releases/download/v${pkgver}/ya-nec-${pkgver}-1-aarch64.pkg.tar.zst")
sha256sums_aarch64=('1799f3511f2773f7a4c1b0659023ca98a40666a994c356a805c422e3a2804873')
noextract=("ya-nec-${pkgver}-1-x86_64.pkg.tar.zst" "ya-nec-${pkgver}-1-aarch64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-nec-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm777 "${pkgdir}/opt/YA-NEC/data"
}
