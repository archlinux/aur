# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=smanookian
_gitname=musinator
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A modern music player for the terminal"

pkgver=0.1.13
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64')
_barch=('x86_64-linux')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc' 'libpipewire' 'opus')
optdepends=('playerctl: control playback from scripts')

install="${_appname}.install"

options=('!strip')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}.tar.gz")
sha256sums_x86_64=('ba5714325bea090d34a7375aa63aeea0e02b6f3ed98a7bbcce18e95e9af4b46a')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" -t "${pkgdir}/usr/bin/"

	install -Dm644 "${_appname}.desktop" -t "${pkgdir}/usr/share/applications/"

	install -Dm644 "${_appname}.svg" -t "${pkgdir}/usr/share/icons/hicolor/scalable/apps/"

	install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}/"

	install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
