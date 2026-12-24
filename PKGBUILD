# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=geovannewashington
_gitname=ytwatch
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A calm way to find and watch YouTube from your terminal"

pkgver=0.9.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux_amd64' 'linux_arm64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('ffmpeg' 'mpv' 'yt-dlp' 'wl-clipboard' 'ueberzugpp')

options=('!strip')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}_${pkgver}_${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}_${pkgver}_${_barch[1]}.tar.gz")
sha256sums_x86_64=('7a8a6ffe75eeaf3ea2ce1aa8099347621116406e164557d5beb058c9e97c228c')
sha256sums_aarch64=('d1ac6b14d590dc5e650deec267e53ffd6e824bf59637fb03f33679a4cf43ceb8')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
