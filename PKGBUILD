# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=Ernold11
_gitname=Termigator
_appname=${_gitname,,}
pkgname=${_appname}-bin
pkgdesc="A lightweight SSH launcher and terminal for your desktop"

pkgver=0.12.2
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('qt6-base' 'qt6-declarative' 'qt6-svg' 'qt6-5compat' 'kirigami' 'qqc2-desktop-style' 'kdeclarative' 'ksvg' 'kconfig' 'kcoreaddons' 'kguiaddons' 'kwidgetsaddons' 'kcolorscheme' 'kiconthemes' 'knotifications' 'kglobalaccel' 'kwindowsystem' 'ttf-font' 'breeze-icons' 'hicolor-icon-theme')
optdepends=('breeze: Breeze widget style outside Plasma'
			'openssh: SSH, SFTP and tunnels'
			'konsole: external terminal'
			'tigervnc: VNC'
			'freerdp: RDP')

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tzst::${_ghurl}/releases/download/${_gitversion}/${_appname}-${pkgver}-${pkgrel}-${arch[0]}.pkg.tar.zst")
sha256sums=('0f7e90002ac8fec93f35eed97d4bb9666a92f4bad9661583add0585e73610ca0')
sha256sums_x86_64=('8ce6fd221d22dfb1435ef063e4a83f1ec0b8fb4046bd1a13832ea9df5803ee65')

noextract=("${source_x86_64[@]%%::*}")


package() {
	cd "${pkgdir}/"

	tar --exclude=".*" -xf "${srcdir}/${_appname}-${arch[0]}-${pkgver}.tzst"

	mv "${pkgdir}/usr/share/licenses/${_appname}" "${pkgdir}/usr/share/licenses/${pkgname}"

	install -Dm644 "${srcdir}/README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
