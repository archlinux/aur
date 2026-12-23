# Maintainer: PaloMiku <palomiku@outlook.com>

pkgname=clawx-bin
_pkgname=${pkgname%-bin}
pkgver="0.7.3"
pkgrel=1
pkgdesc="Desktop interface for OpenClaw AI agents"
arch=('x86_64' 'aarch64')
url='https://github.com/ValueCell-ai/ClawX'
license=('MIT')
depends=('gtk3' 'libnotify' 'nss' 'libxss' 'libxtst' 'xdg-utils' 'at-spi2-core')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source_x86_64=("ClawX-0.7.3-linux-amd64.deb::https://github.com/ValueCell-ai/ClawX/releases/download/v0.7.3/ClawX-0.7.3-linux-amd64.deb")
sha512sums_x86_64=('5b1730fb5da87bf8660373314df39db8359642535cf94b5873bea4f9b161fcfd19c4cfa61bc2b869321916d68a73cf0bc5f61698752e868bc985573a3254231e')
source_aarch64=("ClawX-0.7.3-linux-arm64.deb::https://github.com/ValueCell-ai/ClawX/releases/download/v0.7.3/ClawX-0.7.3-linux-arm64.deb")
sha512sums_aarch64=('38781f20bd38a82ad2c8499d1e99b47e7c769272400ba2c43ba3fecebed892ad16e01689173189a4f7f2095b527b01e4a964cb471a6d4ea459e8f7510235bc5f')

package() {
    local _debdir="${srcdir}/deb-extract"
    local _datadir="${srcdir}/deb-data"
    local _data_archive
    local _deb_arch

    case "${CARCH}" in
        x86_64) _deb_arch='amd64' ;;
        aarch64) _deb_arch='arm64' ;;
        *) echo "Unsupported architecture: ${CARCH}" >&2; return 1 ;;
    esac

    rm -rf "${_debdir}" "${_datadir}"
    mkdir -p "${_debdir}" "${_datadir}"

    cd "${_debdir}"
    ar x "${srcdir}/ClawX-${pkgver}-linux-${_deb_arch}.deb"

    _data_archive=$(printf '%s\n' data.tar.*)
    bsdtar -xf "${_data_archive}" -C "${_datadir}"

    cp -a "${_datadir}/." "${pkgdir}/"
}
