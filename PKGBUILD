# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=BlackKostia
_gitname=duop
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Dual-pane terminal file manager for Linux"

pkgver=3.10.9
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
            'e198bac1ddb7c5189178340c57cb8502113849b071e4db485d028638322a5c8d')
sha256sums_x86_64=('1589c3bd882a794bcc60cd92daa3156d7c62ca3a9e1d545bc7dcc54bf89ca1fa')
sha256sums_aarch64=('c28607d05b7c0b412216efe73cd5eeed7e83494c5156bdb198ae6668462909df')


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
