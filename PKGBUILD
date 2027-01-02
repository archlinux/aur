# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=BlackKostia
_gitname=duop
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Dual-pane terminal file manager for Linux"

pkgver=3.12.0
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
sha256sums=('e5564e1b33db2a23297ac47b125ddc9e523b8b6ba53471db6932d812bac2162b'
            'd4d1835cc8ac00eeec3befd4f768f81b546f0d85d23ba24a94062de441517480')
sha256sums_x86_64=('bae20e6db3fff74a98feac9c6ca15761c21ad72a40f1962ac569e3c1e36ed96a')
sha256sums_aarch64=('2ed62081ad1f83d7becb80a66d7e8b8b04bcb24ee498a03b597896535d9d09b6')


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
