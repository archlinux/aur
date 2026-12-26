# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=Ernold11
_gitname=Termigator
_appname=${_gitname,,}
pkgname=${_appname}-bin
pkgdesc="A lightweight SSH launcher and terminal for your desktop"

pkgver=0.12.1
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
sha256sums=('fc744bff17fbfd04a017b27dfd6621960e7c2e131c4bacda0a13c4d05edeaae7')
sha256sums_x86_64=('4866136422f8d8f981ab73c0c0cd835d441faeaceaaa48658830fdd2e5c1b13f')

noextract=("${source_x86_64[@]%%::*}")


package() {
	cd "${pkgdir}/"

	tar --exclude=".*" -xf "${srcdir}/${_appname}-${arch[0]}-${pkgver}.tzst"

	mv "${pkgdir}/usr/share/licenses/${_appname}" "${pkgdir}/usr/share/licenses/${pkgname}"

	install -Dm644 "${srcdir}/README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
