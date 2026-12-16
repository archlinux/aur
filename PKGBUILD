# Maintainer: ooxx
# Upstream: https://github.com/followcat/hc-tui

pkgname=hc-tui-bin
_pkgname=hc-tui
pkgver=0.1.38
pkgrel=1
pkgdesc="Terminal UI for herdr-core (hc): sidebar with live agent status, tabs, splits, local or over SSH (unofficial)"
arch=('x86_64' 'aarch64')
url="https://github.com/followcat/hc-tui"
license=('Apache-2.0')
provides=('hc-tui')
conflicts=('hc-tui' 'hc-tui-git')
depends=()
optdepends=(
    'herdr-core: local/remote terminal runtime backend (hc)'
    'openssh: attach to remote herdr-core sessions over SSH'
)
options=('!strip' '!debug')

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

# Run ../homebrew/hc-tui-brew.sh sync or updpkgsums to populate real SHA-256 checksums
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4' '4badbab5f95176783601d5f44a05b9a2c36e9cefd6d3b252c9591d38b0b230cb')
sha256sums_x86_64=('4fa32803d884a3d7a8ed9330c3d6732f717b7b89c9e8c470b6c6104c7e7d57d2')
sha256sums_aarch64=('a034097146f257eb5e0f377fc5e1dcb7a6263065a3bad635092431f2dcb1e58a')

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
