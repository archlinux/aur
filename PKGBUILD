# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ya-nec-git
pkgver=1.15.0
pkgrel=1
pkgdesc="Yet Another NEC hamradio antennas calculator, by Costantino IC8TEM (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/YA-NEC"
license=('GPL3')
provides=('ya-nec')
conflicts=('ya-nec')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/YA-NEC/releases/download/v${pkgver}/ya-nec-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('86b29131ead867b32997b3451d3f8a027aff58c82965922fc963fedd9f69a35b')
source_aarch64=("https://github.com/ic8tem/YA-NEC/releases/download/v${pkgver}/ya-nec-${pkgver}-1-aarch64.pkg.tar.zst")
sha256sums_aarch64=('d167ce3ffd724d1d4a6d04d514a6209a53c0e94eb4a70504fd5a5e6eac89d8cf')
noextract=("ya-nec-${pkgver}-1-x86_64.pkg.tar.zst" "ya-nec-${pkgver}-1-aarch64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-nec-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm777 "${pkgdir}/opt/YA-NEC/data"
}
