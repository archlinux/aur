# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=geovannewashington
_gitname=ytwatch
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A calm way to find and watch YouTube from your terminal"

pkgver=0.6.2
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
sha256sums_x86_64=('068650524c14282871b421818087682f29a0f837b2913a3c79b40c21bd421437')
sha256sums_aarch64=('07f7c492243514888a443202c7f1e1d97b4aace4f849b7c9c42306e038e4615a')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
