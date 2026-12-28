# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ip-desk-ctrl-git
pkgver=0.7.5
pkgrel=1
pkgdesc="Encrypted, multi-platform remote desktop. Each PC acts as both a host (it can be accessed and controlled) and a viewer (it can access and control others). By IC8TEM Costantino (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/IP-DESK-CTRL"
license=('GPL3')
provides=('ip-desk-ctrl')
conflicts=('ip-desk-ctrl')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/IP-DESK-CTRL/releases/download/v${pkgver}/ip-desk-ctrl-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('4d62d882cabbddee14e974186977dbee9edfa63526b44b0a0e764ca7339fb5b8')
source_aarch64=("https://github.com/ic8tem/IP-DESK-CTRL/releases/download/v${pkgver}/ip-desk-ctrl-${pkgver}-1-aarch64.pkg.tar.zst")
sha256sums_aarch64=('9bbb87c46b8cf6dbc9c30c9314084d134d9c60510d29abe8783b2f1b5fa521f9')
noextract=("ip-desk-ctrl-${pkgver}-1-x86_64.pkg.tar.zst" "ip-desk-ctrl-${pkgver}-1-aarch64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ip-desk-ctrl-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
}
