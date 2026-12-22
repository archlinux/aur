# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=ghost-downloader-bin
_pkgname=Ghost-Downloader
_debname=com.xychr.ghostdownloader
pkgver=4.7.0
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
)
noextract=("${pkgname%-bin}-${pkgver}-${CARCH}.tar.xz")
source=("${pkgname%-bin}.sh")
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.tar.xz::${_ghurl}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-Linux-arm64.tar.xz")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.tar.xz::${_ghurl}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-Linux-x86_64.tar.xz")
sha256sums=('89e86dcc0bd521ba0c792c7e6ad30c3541805d7972c0498e3c0beda42fac28dc')
sha256sums_aarch64=('0dff563bc87f5cc2aee6c6fb45b54b60ff07abf13680ecebb0f3946f88b36d09')
sha256sums_x86_64=('54b173bfffa83411cb2d20de029660fa9cfefd67582e36a1e495e8b4a78b002a')
makedepends+=('imagemagick')
_generate_icons() {
	_src="${srcdir}/usr/lib/${pkgname%-bin}/logo.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%w' "${_src}[0]") || return 1
	[[ "${_src}" == *.svg ]] && install -Dm644 "${_src}" "${_dir}/scalable/apps/${pkgname%-bin}.svg"
	for _size in 16 22 24 32 48 64 96 128 192 256 512 1024; do
		(( _size <= _max )) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "${_src}[0]" -background none -filter Lanczos -resize "${_size}x${_size}^" \
			-gravity center -extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 "${_dir}/${_size}x${_size}/apps/${pkgname%-bin}.png"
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