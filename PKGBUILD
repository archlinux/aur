# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=ghost-downloader-bin
_pkgname=Ghost-Downloader
_debname=com.xychr.ghostdownloader
pkgver=4.6.6
pkgrel=2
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
sha256sums=('89e86dcc0bd521ba0c792c7e6ad30c3541805d7972c0498e3c0beda42fac28dc')
sha256sums_aarch64=('7648e59bb3e9bb2d0837f76a7944c99c656aaf6219533390ff08c6114b2c6b1c')
sha256sums_x86_64=('9f865e169c88f96cc5b7a0902351d178b12c522d733199fd90b614877e9fa88f')
_generate_icons() {
	local _src="${srcdir}/usr/lib/${pkgname%-bin}/logo.png"
	local _dir="${pkgdir}/usr/share/icons/hicolor"
	local _max _size
	_max=$(magick identify -format '%[fx:min(w,h)]' "$_src") || return 1
	for _size in 16 24 32 48 64 96 128 256 512 1024; do
		(( _size <= _max )) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "$_src" -background none -filter Lanczos \
			-resize "${_size}x${_size}^" -gravity center \
			-extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 \
			"${_dir}/${_size}x${_size}/apps/${pkgname%-bin}.png"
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