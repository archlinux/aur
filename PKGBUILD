# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=ghost-downloader-bin
_pkgname=Ghost-Downloader
_debname=com.xychr.ghostdownloader
pkgver=4.6.5
pkgrel=1
pkgdesc="A multi-threading async downloader with QThread based on PyQt/PySide.多线程下载器,协程下载器"
arch=(
	'aarch64'
	'x86_64'
)
url="https://gd.xychr.com/"
_ghurl="https://github.com/XiaoYouChR/Ghost-Downloader-3"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
depends=(
	'gtk3'
	'qt6-base'
	'qt6-declarative'
	'libxkbcommon-x11'
	'python'
	'python-loguru'
	'python-certifi'
	'ffmpeg'
	'libtorrent-rasterbar'
)
optdepends=(
	'n-m3u8dl-re'
)
makedepends=(
	'gendesk'
	'imagemagick'
)
noextract=("${pkgname%-bin}-${pkgver}-${CARCH}.tar.xz")
source=("${pkgname%-bin}.sh")
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.tar.xz::${_ghurl}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-Linux-arm64.tar.xz")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.tar.xz::${_ghurl}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-Linux-x86_64.tar.xz")
sha256sums=('1ea8181f36e7a4b37f6fbe8c2c9bda7bd92fcc4e7934cedca97eed1826751b67')
sha256sums_aarch64=('c0315ff121d2766b1c2f590b2f3ab2dd7d44002d06d59b54329d792780b75009')
sha256sums_x86_64=('0985e2fb80a9608fc9a2a55a8c9b30540af9d3dd8e0dba1a872cc58688692e79')
_generate_icons() {
	local _src="${srcdir}/usr/lib/${pkgname%-bin}/logo.png" _s _max _last=0 _sizes=()
	_max=$(magick identify -format '%[fx:min(w,h)]' "${_src}") || return 1
	for (( _s=16; _s<=_max; _s*=2 )); do
		_sizes+=("$_s"); _last=$_s; (( _s<=64 && _s*3/2<=_max )) && { _sizes+=("$((_s*3/2))"); _last=$((_s*3/2)); }
	done
	for _s in "${_sizes[@]}"; do
		install -d "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps"; magick "${_src}" -background none -filter Lanczos -resize "${_s}x${_s}^" -gravity center -extent "${_s}x${_s}" -strip -define png:compression-level=9 "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps/${pkgname%-bin}.png"
	done
}
prepare() {
	sed -i -e "
		s/@appname@/${pkgname%-bin}/g
		s/@runname@/${_pkgname}-3.bin/g
	" "${srcdir}/${pkgname%-bin}.sh"
	gendesk -q -f -n \
		--pkgname="${pkgname%-bin}" \
		--pkgdesc="${pkgdesc}" \
		--categories="Network" \
		--name="${_pkgname}" \
		--exec="${pkgname%-bin} %U"
	install -Dm755 -d "${srcdir}/usr/lib/${pkgname%-bin}"
	bsdtar -xf "${pkgname%-bin}-${pkgver}-${CARCH}.tar.xz" -C "${srcdir}/usr/lib/${pkgname%-bin}"
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	cp -a "${srcdir}/usr/lib" "${pkgdir}/usr"
	_generate_icons
	install -Dm644 "${srcdir}/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
}