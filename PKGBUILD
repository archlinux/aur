# Maintainer: Umar Alfarouk <medrivia@gmail.com>
# Co-Maintainer: ooxxcc <chinazp1@gmail.com>
# Upstream: https://github.com/followcat/hc-tui

_pkgname=hc-tui
pkgname=hc-tui-bin
pkgver=0.1.60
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
sha256sums_x86_64=('11ef23dac4a318f314751eea2e8be9ac131f400e8b5b73ed024a2cec45302c67')
sha256sums_aarch64=('94d8261dda424d8133c2d22a939e462161bfe17fdb8b191f9308b90363259727')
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
