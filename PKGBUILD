# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=lynmusic-bin
_pkgname=LynMusic
pkgver=1.1.6
pkgrel=1
pkgdesc="A cross-platform local music player,built with Kotlin Multiplatform."
arch=('x86_64')
url="https://github.com/wesley666/LynMusic"
license=('Apache-2.0')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
    'alsa-lib'
    'vlc'
    'libxtst'
    'libxrender'
)
options=('!emptydirs')
source=(
    "${pkgname%-bin}-${pkgver}.deb::${url}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_amd64.deb"
    "${pkgname%-bin}.sh"
)
sha256sums=('2021575248665ce0b92afe410bd8ef0b13d8ddaae9acac968525e48b742b02b5'
            '2c64a84f19252c8210eb87aac43ce8441ddaca754b8c788f74d898d244032173')
_get_app_dir() {
	find "${srcdir}" -type d -name "bin" -printf '%h\n' 2>/dev/null \
		| while read -r d; do [[ -d "${d}/bin" && -d "${d}/lib" ]] && { echo "$d"; return 0; }; done
}
makedepends+=('imagemagick')
_generate_icons() {
	_src="${_app_dir}/lib/${_pkgname}.png"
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
        s/@runname@/${_pkgname}/g
    " "${srcdir}/${pkgname%-bin}.sh"
    bsdtar -xf "${srcdir}/data."*
    _app_dir="$(_get_app_dir)"
    sed -i -e "
        s/^Exec=.*/Exec=${pkgname%-bin}/g
        s/^Icon=.*/Icon=${pkgname%-bin}/g
        s/^Categories=.*/Categories=AudioVideo;Player;Video;/g
    " "${_app_dir}/lib/${pkgname%-bin}-${_pkgname}.desktop"
}
package() {
    _app_dir="$(_get_app_dir)"
    install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
    install -Dm755 -d "${pkgdir}/usr/lib"
    cp -a "${srcdir}/opt/". "${pkgdir}/usr/lib"
    install -Dm644 "${_app_dir}/lib/${pkgname%-bin}-${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
    install -Dm644 "${_app_dir}/lib/${_pkgname}.png" "${pkgdir}/usr/share/pixmaps/${pkgname%-bin}.png"
}