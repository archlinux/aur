# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=akiyosi
_gitname=zonvie
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="🧟 Zonvie is a Fast, feature-rich Neovim GUI"

pkgver=0.4.8
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x86_64' 'linux-arm64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('neovim' 'harfbuzz' 'glib2' 'libxkbcommon' 'libglvnd' 'wayland' 'freetype2' 'fontconfig' 'hicolor-icon-theme')

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[1]}.tar.gz")
sha256sums=('4dd1f3278546e272143dbc63fb4230edf2faee27dec73e834c85980062224bab'
            '2d88afc70c716ff40f002f6a274da2b58798408a3d08f1b83d0b20d56ca956d0')
sha256sums_x86_64=('e02f9bfceefd2e11ddab3246455782066c392eb720090f9799e1bb7aa7e10765')
sha256sums_aarch64=('35f3d9ee0043d84c37512f3dfb6b27ac34fc13b21d4384b5695f838529ee88f7')


case ${CARCH} in
	${arch[0]})
		_CARCH=${_barch[0]}
	;;

	${arch[1]})
		_CARCH=${_barch[1]}
	;;
esac

package() {
	cd "${srcdir}/${_gitname}-${_gitversion}-${_CARCH}/" || exit

	install -Dm755 bin/${_appname} -t "${pkgdir}/usr/bin/"

	install -Dm644 share/applications/*.desktop -t "${pkgdir}/usr/share/applications/"
	install -Dm644 share/icons/hicolor/256x256/apps/*.png -t "${pkgdir}/usr/share/icons/hicolor/256x256/apps/"

	install -Dm644 "../README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
	install -Dm644 "../LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
