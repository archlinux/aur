# Maintainer: Kazoku <k4zoku@pm.me>
# Contributor: sxlvia <qt715 at proton dot me>

_pkgbase=vosu
pkgname=${_pkgbase}-bin
pkgver=1.2.9
pkgrel=1
pkgdesc='Native osu! telemetry daemon with a local dashboard'
arch=('x86_64')
url='https://github.com/18-lab-dev/vosu'
license=('MIT' 'Apache-2.0')
depends=('glibc' 'libelf' 'zlib' 'libcap' 'icu' 'hicolor-icon-theme')
makedepends=('libarchive')
provides=("${_pkgbase}")
conflicts=("${_pkgbase}")
options=('!strip')
install=vosu.install
_pkgfile="${_pkgbase}-${pkgver}-1-${CARCH}.pkg.tar.zst"
source=("${_pkgfile}::${url}/releases/download/v${pkgver}/${_pkgfile}")
sha256sums=('7477916f5429d3423a73c0b206424cd3e1364926fdb45ce6fa33469c7d38c0b3')

package() {
    bsdtar -xf "${srcdir}/${_pkgfile}" \
        --exclude .BUILDINFO \
        --exclude .MTREE \
        --exclude .PKGINFO \
        --exclude .INSTALL \
        -C "${pkgdir}"
}

