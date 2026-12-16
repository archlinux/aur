# Maintainer: czyt <czytcn@gmail.com>
pkgname=gortex-bin
pkgver=0.64.14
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
sha256sums_x86_64=('245a4ebf1dabf00bce08b476e3566ef7ca1c612b0811c8aec94e9f6180720cbf')
sha256sums_aarch64=('a266ba4d4cf850f915ac6b799b53845bb18a0f72a4e75dde2ec5bf82a9bef65a')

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
