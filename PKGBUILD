# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=geovannewashington
_gitname=ytwatch
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A calm way to find and watch YouTube from your terminal"

pkgver=0.10.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux_amd64' 'linux_arm64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Apache-2.0')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('ffmpeg' 'mpv' 'yt-dlp')
optdepends=(
	'wl-clipboard: copiar links no Wayland'
	'xclip: copiar links no X11'
	'xsel: alternativa ao xclip'
	'ueberzugpp: miniaturas como imagens'
	'libnotify: notificações de vídeos novos'
	'wmctrl: mover a janela do mpv no X11'
	'xdg-utils: abrir links no navegador'
)

options=('!strip')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}_${pkgver}_${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}_${pkgver}_${_barch[1]}.tar.gz")
sha256sums_x86_64=('661adc0c453962fc273910c4ff2558c8ec239d27138c0e17e351bdee784b7a15')
sha256sums_aarch64=('932415b415ad95aded873346ce83e8b0a08406156d8375207acdbe526f3f651c')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
