# Maintainer: Nirvam <marvinbeeblebrox at gmail dot com>
_pkgauthor=matthart1983
_pkgname=diskwatch
pkgname=${_pkgname}-bin
pkgver=0.7.3
pkgrel=2
pkgdesc="Single-host, read-only disk diagnostics TUI (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/${_pkgauthor}/${_pkgname}"
license=('MIT')
depends=('glibc' 'libgcc')
optdepends=(
    'lvm2: full LVM volume group, LV, and PV details (requires root)'
    'smartmontools: SMART health verdict and attribute tables (requires root)'
    'zfs-utils: ZFS pool layout and allocation reporting'
)
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
options=('!strip')

source=(
    "LICENSE-${pkgver}::https://raw.githubusercontent.com/${_pkgauthor}/${_pkgname}/v${pkgver}/LICENSE"
    "README-${pkgver}.md::https://raw.githubusercontent.com/${_pkgauthor}/${_pkgname}/v${pkgver}/README.md"
)
source_x86_64=(
    "${_pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/${_pkgauthor}/${_pkgname}/releases/download/v${pkgver}/${_pkgname}-linux-x86_64.tar.gz"
)
source_aarch64=(
    "${_pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/${_pkgauthor}/${_pkgname}/releases/download/v${pkgver}/${_pkgname}-linux-aarch64.tar.gz"
)

sha256sums=('e78d969849862ac5abf431de8929c62759311a0cc58fd404eaf30996ab3f9162'
            '36f20deda748decbf772e66851b46746f35964de2833444cc52e6da290f1101c')
sha256sums_x86_64=('ed4ac55524f1fd2a491b1445b1125d8467c4b8d9ae5c8c5bd3f78ae053eab1cc')
sha256sums_aarch64=('dea8ac806c256705143013c756aa2bedf1de7b87b754d59df3f43cc2033eb048')

package() {
    install -Dm755 "${srcdir}/${_pkgname}-linux-${CARCH}" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${srcdir}/README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
