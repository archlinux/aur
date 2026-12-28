# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: tytan652 <tytan652@tytanium.xyz>

_gitauthor=epasveer
_gitname=seer
_appname=${_gitname}gdb
pkgname=${_gitname}-gdb
pkgdesc="A gui frontend to gdb"

pkgver=2.8
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x86_64' 'linux-aarch64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('GPL-3.0-or-later')

provides=("${_appname}")

makedepends=('git' 'cmake' 'qt6-base' 'qt6-svg' 'qt6-charts')
depends=('glibc' 'libgcc' 'libstdc++' 'qt6-base' 'qt6-svg' 'qt6-charts' 'hicolor-icon-theme')

options=('!strip')

source=("${pkgname}-${pkgver}::git+${_ghurl}.git#tag=${_gitversion}")
sha256sums=('96143600fcc9fb0da42485e907cd05daa378e601eac2d3cf6d13081db3cdfa0f')

_srcdir="${pkgname}-${pkgver}"
_builddir='build'

build() {
	cmake -B build -S ${_srcdir}/src/ \
		-DCMAKE_INSTALL_PREFIX='/usr' \
		-DCONFIG_SEER_INSTALL_ICONS=1 \
		-DCMAKE_BUILD_TYPE=None \
		-Wno-dev

	cmake --build "${_builddir}" -t "${_appname}"
}

package() {
	cd "${srcdir}/" || exit

	DESTDIR="${pkgdir}" cmake --install "${_builddir}"

	install -Dm644 "${_srcdir}/src/resources/${_appname}.desktop" -t "${pkgdir}/usr/share/applications/"

	install -Dm644 "${_srcdir}/src/resources/${_appname}.metainfo.xml" -t "${pkgdir}/usr/share/metainfo/"

	install -Dm644 "${_srcdir}/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}/"

	install -Dm644 "${_srcdir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
