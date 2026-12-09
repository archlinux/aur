# Maintainer: czyt <czytcn@gmail.com>
pkgname=gortex-bin
pkgver=0.64.13
pkgrel=1
pkgdesc="High-performance code-intelligence engine for AI agents and IDEs, indexing repositories into a knowledge graph"
arch=('x86_64' 'aarch64')
url="https://gortex.dev"
license=('Apache-2.0')
depends=('glibc')
provides=('gortex')
conflicts=('gortex')
options=('!strip' '!debug')
source_x86_64=("gortex_linux_amd64.deb::https://github.com/zzet/gortex/releases/download/v${pkgver}/gortex_linux_amd64.deb")
source_aarch64=("gortex_linux_arm64.deb::https://github.com/zzet/gortex/releases/download/v${pkgver}/gortex_linux_arm64.deb")
sha256sums_x86_64=('0ce7996d2adedb9662ba498e1786645a6a0940f7e460598b661c1ff42a418567')
sha256sums_aarch64=('a49831c8cf364c8f38a0087d1900dca70e26ee76e2658c7ef23f543a8bc01614')

package() {
    local _deb_x86_64="gortex_linux_amd64.deb"
    local _deb_aarch64="gortex_linux_arm64.deb"

    local _deb_var="_deb_${CARCH}"
    local _deb="${!_deb_var}"
    [[ -n "${_deb}" ]] || { echo "unsupported arch: ${CARCH}" >&2; return 1; }

    # Dynamically select the data archive member in case deb compression changes
    local _data_member
    _data_member=$(ar t "${srcdir}/${_deb}" | awk '/^data\.tar\.(gz|xz|zst|bz2|lzma)$/ { print; exit }')
    [[ -n "${_data_member}" ]] || { echo "deb has no supported data archive" >&2; return 1; }

    ar p "${srcdir}/${_deb}" "${_data_member}" |
        bsdtar --no-same-owner -xf - -C "${pkgdir}"

    chmod -R u=rwX,go=rX "${pkgdir}"
}
