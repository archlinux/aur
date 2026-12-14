# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=arnauda-gh
_gitname=Alwide
_appname=${_gitname,,}
_execname=al
pkgname=${_appname}-bin
pkgdesc="The Modern TUI IDE. The intuitive experience in your terminal."

pkgver=1.1.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x86_64' 'linux-arm64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Apache-2.0')

provides=("${_appname}")
conflicts=("${_appname}")

makedepends=('perl')
depends=('glibc' 'ncurses')

install="${_appname}.install"

options=(!strip)

source=("ASSETS-${pkgver}.zip::${_ghurl}/releases/download/${_gitversion}/${_appname}-assets.zip"
		"README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[1]}.tar.gz")
sha256sums=('8e2d2d200de52d8ba3b2b689c2a3df73014b4981ee8ab0271136fedee9bb8c1b'
            '963f9ec87fa18574adf59bc4b97d72bcde96b2bd178ffc942eb2d456245eadf1'
            'c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('180fffd63946267f00988251c619f6e018f5944d7214c224b26324d3e9e84a83')
sha256sums_aarch64=('3aa798a60e9c1b8ff33b85e7593cdc7c7d6e566986879af47a92bd90205c21aa')


prepare() {
	cd "${srcdir}/" || exit

	_new_path="/usr/share/${_appname}"
	_old_path="/usr/local/share/${_appname}"
	_old_len=$(echo -n "${_old_path}" | wc -m)
	perl -i -0777 -pe "s|${_old_path}|pack('A' . ${_old_len}, '${_new_path}')|e" "${_execname}"
}

package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_execname}" "${pkgdir}/usr/bin/${_appname}"

	_assets_folder="${pkgdir}/usr/share/${_appname}"
	install -dm755 "${_assets_folder}/"
	cp -rf "assets/"* "${_assets_folder}/"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
