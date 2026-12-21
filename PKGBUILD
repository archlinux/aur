# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=easytv-bin
_pkgname=easyTV
_zhsname='极简TV'
pkgver=3.0.0
pkgrel=1
pkgdesc="A lightweight IPTV player, supports all platforms and Android TV big screens. Welcome to download and experience!(Prebuilt version)一款轻量级IPTV播放器"
arch=(
    'aarch64'
    'x86_64'
)
url="https://github.com/aiyakuaile/easy_tv_live"
license=('CC-BY-NC-SA-4.0')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
    'gtk3'
    'alsa-lib'
    'libpulse'
)
makedepends=(
    'gendesk'
)
source=(
    "LICENSE-${pkgver}::https://raw.githubusercontent.com/aiyakuaile/easy_tv_live/${pkgver}/LICENSE"
    "${pkgname%-bin}.sh"
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.deb::${url}/releases/download/${pkgver}/${_pkgname}-${pkgver}-linux-arm64.deb")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.deb::${url}/releases/download/${pkgver}/${_pkgname}-${pkgver}-linux-amd64.deb")
sha256sums=('ed29e69fccc7077eb337382e4b22599586eadb471e18198e59ad0c8219752be8'
            'd7002fa1a9ae60749490e982fa8a4f4622f7381b02559f5b014df033c0773a3c')
sha256sums_aarch64=('e214e3f44a26d1ed540e451941aa2c37a892ef63388f0e729ce6516f0cca3910')
sha256sums_x86_64=('ee3be9ffdabea19f49104e00cca0e5ca7cd8585e3a1dd667f45f1824d4c34f00')
makedepends+=('imagemagick')
_generate_icons() {
	_src="${srcdir}/usr/lib/${pkgname%-bin}-live/data/flutter_assets/assets/images/logo.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%w' "${_src}[0]") || return 1
	for _size in 16 22 24 32 48 64 96 128 192 256; do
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
        s/@runname@/easy_tv_live/g
    " "${srcdir}/${pkgname%-bin}.sh"
    bsdtar -xf "${srcdir}/data."*
    sed -i -e "
        s/^Exec=.*/Exec=${pkgname%-bin}/g
        s/^Icon=.*/Icon=${pkgname%-bin}/g
    " "${srcdir}/usr/share/applications/${pkgname%-bin}-live.desktop"
}
package() {
    install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
    install -Dm755 -d "${pkgdir}/usr/lib/${pkgname%-bin}"
    cp -a "${srcdir}/usr/lib/${pkgname%-bin}-live/." "${pkgdir}/usr/lib/${pkgname%-bin}"
    _generate_icons
    install -Dm644 "${srcdir}/usr/share/applications/${pkgname%-bin}-live.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
    install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}