# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=yesplaymusic-bin
_pkgname=YesPlayMusic
pkgver=3.2.0
pkgrel=1
pkgdesc="A better-looking desktop music player for local files, media servers, and plugins.高颜值的桌面音乐播放器，音乐源由插件提供"
arch=(
	'aarch64'
	'x86_64'
)
url="https://yesplaymusic.0xtangerine.com"
_ghurl="https://github.com/qier222/YesPlayMusic"
license=('GPL-3.0-or-later')
depends=(
	'glibc'
	'hicolor-icon-theme'
)
provides=("${pkgname%-bin}=${pkgver}")
conflicts=(
	"${pkgname%-bin}"
	"${pkgname%-bin}-electron"
	"${pkgname%-bin}osd-electron"
	"${pkgname%-bin}osd-origin"
	"my-${pkgname%-bin}"
	"r3play"
	"r3playx"
)
source=("LICENSE-${pkgver}::https://raw.githubusercontent.com/qier222/YesPlayMusic/v${pkgver//_/-}/LICENSE")
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.tar.gz::${_ghurl}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-arm64.tar.gz")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.tar.gz::${_ghurl}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-x64.tar.gz")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_aarch64=('1f81f84f07654769295b691b8447b25fc09b0fa6c03b9ef16ab0c1e197b8b10f')
sha256sums_x86_64=('318dd4181c81b00c1b2ddf4be64cd51dbce4fe5ab9a879d9010f9437feedfede')
_get_app_dir() {
	find "${srcdir}" -type f \( -name "${pkgname%-bin}" -o -name "${pkgname%-bin}.desktop" \) -printf '%h\n' 2>/dev/null \
		| while read -r d; do [[ -f "${d}/${pkgname%-bin}" && -f "${d}/${pkgname%-bin}.desktop" ]] && { echo "$d"; return 0; }; done
}
makedepends+=('imagemagick')
_generate_icons() {
	_src="${_app_dir}/${pkgname%-bin}.png"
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
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${_app_dir}/${pkgname%-bin}" -t "${pkgdir}/usr/lib/${pkgname%-bin}"
	install -Dm644 "${_app_dir}/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
	_generate_icons
	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}