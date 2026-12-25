# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=BlackKostia
_gitname=duop
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Dual-pane terminal file manager for Linux"

pkgver=3.9.0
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
sha256sums=('f7e090a08a0029b41a86cf66ec90d7fd38e2f97b6f4752d85aca3080b2d19217'
            'f4554d351636413020926dd8327968f4403b3fcb5ae7101e367b945455fa3d96')
sha256sums_x86_64=('12b05a7e9edb1c05e400b4824d065658bba39f6944c667b47429de6151be466f')
sha256sums_aarch64=('8482fa6bb4a363c3f8121ed1ba75f0fe2c813d269bf25dee026578e77109db4d')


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
