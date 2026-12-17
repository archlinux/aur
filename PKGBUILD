# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>


_gitauthor=GermanEmpire
_gitname=termos
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc='A keyboard-first window manager for terminal apps'

pkgver=0.3.13
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('GPL-3.0-or-later')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc' 'systemd')
optdepends=(
	'kbd: console fonts on a bare TTY (setfont)'
	'gpm: mouse on a bare TTY'
	'cage: termos as a session on the graphical login screen'
	'foot: terminal for the login screen session'
	'wlr-randr: screen resolution and scale in the login screen session'
	'ttf-nerd-fonts-symbols-mono: icons on the top bar'
	'brightnessctl: screen brightness keys and bar module'
	'wireplumber: volume keys and bar module (wpctl)'
	'libpulse: volume keys and bar module (pactl)'
	'alsa-utils: volume keys and bar module (amixer)'
	'wl-clipboard: system clipboard on Wayland'
	'xclip: system clipboard on X11'
	'btop: default CPU/RAM bar click action'
	'networkmanager: default network bar click action (nmtui)'
)

install=${_appname}.install

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tzst::${_ghurl}/releases/download/${_gitversion}/${_appname}-${pkgver}-${pkgrel}-${arch[0]}.pkg.tar.zst")
sha256sums=('1437bd3a3473670d9fc5c7966d5f8fe801adaa0a778dab226aa5ac30c8000677'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('812ed97966c6d3a32b66dbaf6b6349e3ff4dfeda73f55446e586acbdfc3de07a')

noextract=("${source_x86_64[@]%%::*}")


package() {
	cd "${pkgdir}/"

	tar --exclude=".*" --exclude="usr/share/licenses" --exclude="usr/share/doc" -xf "${srcdir}/${_appname}-${CARCH}-${pkgver}.tzst"

	install -Dm644 ${srcdir}/README-${pkgver}.md ${pkgdir}/usr/share/doc/${pkgname}/README.md

	install -Dm644 ${srcdir}/LICENSE-${pkgver} ${pkgdir}/usr/share/licenses/${pkgname}/LICENSE
}
