# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=geovannewashington
_gitname=ytwatch
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A calm way to find and watch YouTube from your terminal"

pkgver=0.5.1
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
sha256sums_x86_64=('c69256a6d9d691a16e848cc3812200d450c4ce60183e9839feac65757eff9038')
sha256sums_aarch64=('19e5523e546c17fefe8817795eb065fc856842e7641747ef315c925df5340f9a')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
