# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ip-desk-ctrl-git
pkgver=0.7.6
pkgrel=1
pkgdesc="Encrypted, multi-platform remote desktop. Each PC acts as both a host (it can be accessed and controlled) and a viewer (it can access and control others). By IC8TEM Costantino (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/IP-DESK-CTRL"
license=('GPL3')
provides=('ip-desk-ctrl')
conflicts=('ip-desk-ctrl')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/IP-DESK-CTRL/releases/download/v${pkgver}/ip-desk-ctrl-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('7e15ff3767057dbd0be30a1370c23f6e05fdbc2432f980713443ff93e3adc63f')
source_aarch64=("https://github.com/ic8tem/IP-DESK-CTRL/releases/download/v${pkgver}/ip-desk-ctrl-${pkgver}-1-aarch64.pkg.tar.zst")
sha256sums_aarch64=('efd9191aa72ee7a605035a20f70a547c25d3dd91fe425f139f37328a8f218277')
noextract=("ip-desk-ctrl-${pkgver}-1-x86_64.pkg.tar.zst" "ip-desk-ctrl-${pkgver}-1-aarch64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ip-desk-ctrl-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
}
