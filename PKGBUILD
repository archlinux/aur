# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=shadps4-bin
_pkgname=shadPS4
_debname="net.${pkgname%-bin}.${_pkgname}"
pkgver=0.22.0
pkgrel=1
pkgdesc="Sony PlayStation 4 emulator."
arch=('x86_64')
url="https://shadps4.net/"
_ghurl="https://github.com/shadps4-emu/shadPS4"
license=('GPL-2.0-only')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'util-linux-libs'
	'zlib-ng-compat'
	'alsa-lib'
	'hicolor-icon-theme'
)
source=(
	"${pkgname%-bin}-${pkgver}.zip::${_ghurl}/releases/download/v.${pkgver}/${pkgname%-bin}-linux-sdl-${pkgver}.zip"
	"${pkgname%-bin}.sh"
)
sha256sums=('728a44c433dce59dceff0c24e66fe6e786e2edf3e4243084afd40253ca666a66'
            'c2668b966dc1f5fef271c64e1749cf136e26b42dd9f993f063c69900a191e323')
_get_app_dir() {
	printf '%s\n' "${srcdir}/squashfs-root"
}
makedepends+=('imagemagick')
_generate_icons() {
	_src="${_app_dir}/usr/share/icons/hicolor/512x512/apps/${_debname}.png"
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
		s/@runname@/${pkgname%-bin}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	chmod +x "${srcdir}/Shadps4-sdl.AppImage"
	rm -rf "${srcdir}/squashfs-root"
	"${srcdir}/Shadps4-sdl.AppImage" --appimage-extract > /dev/null
	_app_dir="$(_get_app_dir)"
	sed -i -e "
		s/^Exec=.*/Exec=${pkgname%-bin}/g
		s/^Icon=.*/Icon=${pkgname%-bin}/g
	" "${_app_dir}/usr/share/applications/${_debname}.desktop"
	find "${_app_dir}" -type d -exec chmod 755 {} +
}
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "${_app_dir}/usr/"{bin,lib,optional} "${pkgdir}/usr/lib/${pkgname%-bin}"
	_generate_icons
	install -Dm644 "${_app_dir}/usr/share/applications/${_debname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
}