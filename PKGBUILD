# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ya-nec-git
pkgver=1.13.0
pkgrel=1
pkgdesc="Yet Another NEC hamradio antennas calculator, by Costantino IC8TEM (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/YA-NEC"
license=('GPL3')
provides=('ya-nec')
conflicts=('ya-nec')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/YA-NEC/releases/download/v${pkgver}/ya-nec-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('de0d1c4f1f413d6a9b27e9716514e09ec95f72978399f591f071124c0328a5fd')
source_aarch64=("https://github.com/ic8tem/YA-NEC/releases/download/v${pkgver}/ya-nec-${pkgver}-1-aarch64.pkg.tar.zst")
sha256sums_aarch64=('e8f4a79d64240cc7fa7779743fbf38507bf5b3a7d4b76e6d937e7e1cb4c2a8ea')
noextract=("ya-nec-${pkgver}-1-x86_64.pkg.tar.zst" "ya-nec-${pkgver}-1-aarch64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-nec-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm777 "${pkgdir}/opt/YA-NEC/data"
}
