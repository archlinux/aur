# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=BlackKostia
_gitname=duop
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Dual-pane terminal file manager for Linux"

pkgver=3.10.5
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x86_64' 'linux-aarch64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source=("HOTKEYS-${pkgver}.md::${_ghurlraw}/docs/HOTKEYS.md"
		"USER_GUIDE-${pkgver}.md::${_ghurlraw}/docs/USER_GUIDE.md")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_barch[1]}.tar.gz")
sha256sums=('22c1df95f47f958e8cddd7db3e7503ad3d1ed04e84e39b0c6de367a3263cc06b'
            'bedf7709dd148b58cc95f7a720bbd1a997a26e28bfbf0ba11e5664ea1a5f232d')
sha256sums_x86_64=('82246963063fcc952488138667e4e14c1709d59bca0e8d2c384e0dc5679e16af')
sha256sums_aarch64=('639fc0284dfbf5cdccd47bade8e1cadf0a6fb54121f6fc0f0daf1e24e5b3ed31')


case ${CARCH} in
	${arch[0]})
		_CARCH=${_barch[0]}
	;;

	${arch[1]})
		_CARCH=${_barch[1]}
	;;
esac

package() {
	cd "${srcdir}/${_appname}-${pkgver}-${_CARCH}/" || exit

	install -Dm755 ${_appname} -t "${pkgdir}/usr/bin/"

	install -Dm755 ${_appname}-cd.sh -t "${pkgdir}/usr/share/${_appname}/"

	install -Dm755 lang/*.lang -t "${pkgdir}/usr/share/${_appname}/lang/"
	install -Dm755 layouts/*.layout -t "${pkgdir}/usr/share/${_appname}/layouts/"

	install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
	install -Dm644 ../HOTKEYS-${pkgver}.md "${pkgdir}/usr/share/doc/${pkgname}/HOTKEYS.md"
	install -Dm644 ../USER_GUIDE-${pkgver}.md "${pkgdir}/usr/share/doc/${pkgname}/USER_GUIDE.md"

	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
