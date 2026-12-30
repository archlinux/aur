# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=BlackKostia
_gitname=duop
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Dual-pane terminal file manager for Linux"

pkgver=3.10.3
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
sha256sums=('89d923bae1329431bcc1878be31b8d5cf71e1b7661ae822e7d676d228791a6c9'
            'bedf7709dd148b58cc95f7a720bbd1a997a26e28bfbf0ba11e5664ea1a5f232d')
sha256sums_x86_64=('a93d1dc3a427b557479f6b4e410f23e6900d37649533def60adf30dd7be59c6e')
sha256sums_aarch64=('768db9ada6bc7fb4b11f8d9f58d847e6d7f1fbcbe05038d189caa0a7c226e7f8')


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
