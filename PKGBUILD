# Maintainer: Eternal_night <learnzwk@gmail.com>
pkgname=dsh-next-bin
pkgver=2.0.32_next
pkgrel=1
pkgdesc="DSH Desktop NEXT - desktop client for DeepSeek Harness"
arch=('x86_64')
options=('!strip' '!debug')
url="https://github.com/anywhere-labs/dsh-desktop"
license=('custom')

depends=('gtk3' 'libnotify' 'nss' 'libxss' 'libxtst' 'at-spi2-core' 'xdg-utils' 'util-linux' 'libsecret' 'mesa' 'alsa-lib')
makedepends=('binutils' 'libarchive')
checkdepends=('desktop-file-utils')

source_x86_64=("${url}/releases/download/v${pkgver//_/-}/DSH-NEXT-${pkgver//_/-}-amd64.deb")
sha256sums_x86_64=('dfde9bbf3f647f2690ec76c369ba95a62a889d67f7713c4dc53156e2c9e4a261')

prepare() {
    local _deb="DSH-NEXT-${pkgver//_/-}-amd64.deb"

    (cd "${srcdir}" && ar x "${_deb}")
    rm -rf "${srcdir}/pkgroot"
    mkdir -p "${srcdir}/pkgroot"
    bsdtar -xf "${srcdir}"/data.tar.* -C "${srcdir}/pkgroot"

    mv "${srcdir}/pkgroot/opt/DSH NEXT" "${srcdir}/pkgroot/opt/dsh-desktop-next"

    local _desktop="${srcdir}/pkgroot/usr/share/applications/dsh-desktop-next.desktop"
    if [ -f "${_desktop}" ]; then
        sed -i 's|/opt/DSH NEXT|/opt/dsh-desktop-next|g' "${_desktop}"
    fi
}

check() {
    local _root="${srcdir}/pkgroot"
    local _desktop="${_root}/usr/share/applications/dsh-desktop-next.desktop"
    local _output

    test -x "${_root}/opt/dsh-desktop-next/dsh-desktop-next"
    test -f "${_desktop}"
    if ! _output=$(desktop-file-validate "${_desktop}" 2>&1); then
        printf '%s\n' "${_output}" >&2
        return 1
    fi
}

package() {
    bsdtar -xf "${srcdir}"/data.tar.* -C "${pkgdir}"

    mv "${pkgdir}/opt/DSH NEXT" "${pkgdir}/opt/dsh-desktop-next"

    local _desktop="${pkgdir}/usr/share/applications/dsh-desktop-next.desktop"
    if [ -f "${_desktop}" ]; then
        sed -i 's|/opt/DSH NEXT|/opt/dsh-desktop-next|g' "${_desktop}"
    fi
}
