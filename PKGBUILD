# Maintainer: czyt <czytcn@gmail.com>
pkgname=gitea-cli-bin
pkgver=2.3.0
pkgrel=1
pkgdesc="The official CLI for Gitea: manage repositories, issues, pull requests, releases and Actions from the command line"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://gitea.com/gitea/cli"
license=('MIT')
depends=('git')
provides=('gitea-cli')
conflicts=('gitea-cli')
# The program is a static Go build: stripping it would rewrite upstream's
# binary for no gain, and a debug package would be just as large.
options=('!strip' '!debug')

_deb_x86_64="gitea-cli_${pkgver}_amd64.deb"
_deb_aarch64="gitea-cli_${pkgver}_arm64.deb"
_deb_armv7h="gitea-cli_${pkgver}_armhf.deb"

_releases="https://gitea.com/gitea/cli/releases/download/v${pkgver}"

source_x86_64=("${_deb_x86_64}::${_releases}/${_deb_x86_64}")
source_aarch64=("${_deb_aarch64}::${_releases}/${_deb_aarch64}")
source_armv7h=("${_deb_armv7h}::${_releases}/${_deb_armv7h}")

noextract=("${_deb_x86_64}" "${_deb_aarch64}" "${_deb_armv7h}")

sha256sums_x86_64=('ee9b23161c94e1a9575ae2014738ff156c10d39f40e6b0e07e652039a7f6e95d')
sha256sums_aarch64=('61e5a1a8fd10d64244879353bd370abd0bd73dd0d8cc1a31083f8a15eb0b95b5')
sha256sums_armv7h=('c4b23dc269ea88a20b1111c6cef1a2f949709dcf7e6b367c832edfaa530227ec')

package() {
    local deb_var="_deb_${CARCH}"
    local deb="${!deb_var}"
    local data_archive

    data_archive="$(bsdtar -tf "${srcdir}/${deb}" | sed -n '/^data\.tar/{p;q;}')"
    [[ -n "$data_archive" ]] || { echo "No data.tar.* member in ${deb}" >&2; return 1; }
    bsdtar -xOf "${srcdir}/${deb}" "$data_archive" | bsdtar --no-same-owner -xf - -C "${pkgdir}"

    # The program, the completions and the manual pages land in the places
    # Arch expects them already; only the licence has to move.
    install -d "${pkgdir}/usr/share/licenses/${pkgname}"
    mv "${pkgdir}/usr/share/licenses/gitea-cli/LICENSE" \
       "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    rmdir "${pkgdir}/usr/share/licenses/gitea-cli"
}
