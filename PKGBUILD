# Maintainer: czyt <czytcn@gmail.com>
pkgname=little-snitch-bin
pkgver=1.1.1
pkgrel=1
pkgdesc="Little Snitch for Linux - monitors outgoing network connections and lets you decide which applications are allowed to connect to the internet"
arch=('x86_64' 'aarch64' 'ppc64le' 'riscv64')
url="https://obdev.at/products/littlesnitch"
license=('GPL-2.0-only' 'LicenseRef-Obdev-Freeware')
depends=('pam' 'sqlite' 'gcc-libs' 'libcap-ng' 'audit')
provides=('littlesnitch')
conflicts=('littlesnitch')
install=little-snitch-bin.install
options=('!strip')
source_x86_64=("littlesnitch-${pkgver}-1-x86_64.pkg.tar.zst::https://obdev.at/downloads/littlesnitch-linux/littlesnitch-${pkgver}-1-x86_64.pkg.tar.zst")
source_aarch64=("littlesnitch-${pkgver}-1-aarch64.pkg.tar.zst::https://obdev.at/downloads/littlesnitch-linux/littlesnitch-${pkgver}-1-aarch64.pkg.tar.zst")
source_ppc64le=("littlesnitch-${pkgver}-1-ppc64le.pkg.tar.zst::https://obdev.at/downloads/littlesnitch-linux/littlesnitch-${pkgver}-1-ppc64le.pkg.tar.zst")
source_riscv64=("littlesnitch-${pkgver}-1-riscv64.pkg.tar.zst::https://obdev.at/downloads/littlesnitch-linux/littlesnitch-${pkgver}-1-riscv64.pkg.tar.zst")
sha256sums_x86_64=('3d0ba11bc7dfce7f8536994b80e688d486e9c0c4e1a95fec68e4f6f6361296d9')
sha256sums_aarch64=('89ab3b0cfbe6a0b66ec5b9ec715cc15bff333940e6451b121949bb384236872f')
sha256sums_ppc64le=('219e23f072614dc3a6248a3c1afa5233de4710040ecbf716bf3be9bdc72c58fd')
sha256sums_riscv64=('0594a987d0acb81a69763a8fb979fbc34fc4263c50a4627b0e2710a9d301ef49')

package() {
    # Extract the pacman package directly
    tar -xf "${srcdir}/littlesnitch-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}" \
        --exclude='.PKGINFO' \
        --exclude='.MTREE' \
        --exclude='.INSTALL'

    # Install license
    install -Dm644 "${pkgdir}/usr/share/doc/littlesnitch/copyright" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
