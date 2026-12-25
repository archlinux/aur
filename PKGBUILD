# Maintainer: Umar Alfarouk <medrivia@gmail.com>
# Co-Maintainer: ooxxcc <chinazp1@gmail.com>
# Upstream: https://github.com/followcat/hc-tui

_pkgname=hc-tui
pkgname=hc-tui-bin
pkgver=0.1.58
pkgrel=1
pkgdesc="Terminal UI for herdr-core (hc): sidebar with live agent status, tabs, splits, local or over SSH (unofficial)"
arch=('x86_64' 'aarch64')
url="https://github.com/followcat/hc-tui"
license=('Apache-2.0')
depends=()
optdepends=(
    'herdr-core: local/remote terminal runtime backend (hc)'
    'openssh: attach to remote herdr-core sessions over SSH'
)
provides=("hc-tui=$pkgver")
conflicts=('hc-tui' 'hc-tui-git')
source=(
    "LICENSE-${pkgver}::https://raw.githubusercontent.com/followcat/hc-tui/v${pkgver}/LICENSE"
    "NOTICE-${pkgver}::https://raw.githubusercontent.com/followcat/hc-tui/v${pkgver}/NOTICE"
)
source_x86_64=(
    "${_pkgname}-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-x86_64-unknown-linux-musl.tar.gz"
)
source_aarch64=(
    "${_pkgname}-${pkgver}-aarch64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-aarch64-unknown-linux-musl.tar.gz"
)
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4'
            '4badbab5f95176783601d5f44a05b9a2c36e9cefd6d3b252c9591d38b0b230cb')
sha256sums_x86_64=('fa74afb42662ff0b1e55a8d6778860d960c63f8dacb52bb8ec6ede67a4a434e6')
sha256sums_aarch64=('4d0357407794cad1ac15d4c3608d96d505bb914bef038341398b5e10e9385304')
options=('!strip' '!debug')

package() {
    local _bin
    if [[ -f "${srcdir}/${_pkgname}" ]]; then
        _bin="${srcdir}/${_pkgname}"
    else
        _bin="$(find "${srcdir}" -maxdepth 2 -type f -name "${_pkgname}" | head -n 1)"
    fi

    if [[ -z "${_bin}" || ! -f "${_bin}" ]]; then
        error "Could not locate extracted ${_pkgname} binary in ${srcdir}"
        return 1
    fi

    install -Dm755 "${_bin}" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${srcdir}/NOTICE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
