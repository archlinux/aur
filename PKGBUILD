# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
_appname=qingjian
pkgname="fcitx5-${_appname}-bin"
pkgver=0.4.0
pkgrel=2
pkgdesc="青简输入法 Linux/Fcitx5 官方支持版（Rust Server + Fcitx5 插件 + 设置程序 + 离线数据模型）"
arch=('x86_64')
url="https://qingjian.app"
_gturl="https://gitee.com/qingjian-team/qingjian"
_ghrel="https://github.com/zxp19821005/My_AUR_Files/releases/download/qingjian-mirror"
license=('GPL-3.0-or-later')
conflicts=("${pkgname%-bin}")
provides=("${pkgname%-bin}=${pkgver}")
depends=(
	'fcitx5'
	'openssl-3'
	'hicolor-icon-theme'
	'glibc'
	'fcitx5-gtk'
	'fcitx5-qt'
	'fcitx5-configtool'
)
makedepends=('imagemagick')
options=('!strip')
source=(
	"${_appname}-main-${pkgver}.deb::${_ghrel}/${_appname}-${pkgver}-linux-x86_64.deb"
	"${_appname}-fcitx5-${pkgver}.deb::${_ghrel}/${_appname}-fcitx5-${pkgver}-linux-x86_64.deb"
	"${_appname}-settings-${pkgver}.tar.gz::${_ghrel}/${_appname}-settings-${pkgver}.tar.gz"
	"${_appname}-settings.desktop"
	"${_appname}-server.service"
)
noextract=(
	"${_appname}-main-${pkgver}.deb"
	"${_appname}-fcitx5-${pkgver}.deb"
)
sha256sums=('253caffd434534c74799e312a9497c4640e984b131c4a5e993216574793f8d13'
            '95153f39322f24903186ab3c1dab5976c9b47fa469e956bd59248814a8926f8e'
            '8ddc6fb32109b6e9243dcd5c42735c8242005d74cfc87f6b96b5cd9b04f57390'
            '9d3f600a7a13aba120a8e7025547ba8f32bbd41916175ac31450404ca3d5e205'
            'b543cdc876b02e14602fb84399afbcd1a57add840b10d8b1ce532099ad8b3516')
install="${pkgname%-bin}.install"
_unpack_deb() {
	local _deb="$1" _dest="$2"
	install -d "${_dest}"
	bsdtar -xf "${srcdir}/${_deb}" -C "${_dest}"
	bsdtar -xf "${_dest}/data.tar.xz" -C "${_dest}"
}
_generate_icons() {
	local _src="${srcdir}/main/usr/share/icons/hicolor/256x256/apps/${_appname}.png" _s _max _last=0 _sizes=()
	_max=$(magick identify -format '%[fx:min(w,h)]' "${_src}") || return 1
	for ((_s = 16; _s <= _max; _s *= 2)); do
		_sizes+=("$_s")
		_last=$_s
		((_s <= 64 && _s * 3 / 2 <= _max)) && {
			_sizes+=("$((_s * 3 / 2))")
			_last=$((_s * 3 / 2))
		}
	done
	for _s in "${_sizes[@]}"; do
		install -d "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps"
		magick "${_src}" -background none -filter Lanczos -resize "${_s}x${_s}^" -gravity center -extent "${_s}x${_s}" -strip -define png:compression-level=9 "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps/${pkgname%-bin}.png"
	done
}
prepare() {
	_unpack_deb "${_appname}-main-${pkgver}.deb" "${srcdir}/main"
	_unpack_deb "${_appname}-fcitx5-${pkgver}.deb" "${srcdir}/fcitx5"
}
package() {
	install -d "${pkgdir}/usr/share/${_appname}" "${pkgdir}/usr/share/icons"
	install -Dm755 "${srcdir}/main/usr/bin/${_appname}-linux-server" -t "${pkgdir}/usr/bin"
	cp -a "${srcdir}/main/usr/share/${_appname}/resources" "${pkgdir}/usr/share/${_appname}/"
	_generate_icons
	install -Dm644 "${srcdir}/main/usr/share/doc/${_appname}/copyright" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm755 "${srcdir}/fcitx5/usr/lib/x86_64-linux-gnu/fcitx5/${_appname}.so" "${pkgdir}/usr/lib/fcitx5/${_appname}.so"
	install -Dm644 "${srcdir}/fcitx5/usr/share/fcitx5/addon/${_appname}.conf" -t "${pkgdir}/usr/share/fcitx5/addon"
	install -Dm644 "${srcdir}/fcitx5/usr/share/fcitx5/inputmethod/${_appname}.conf" -t "${pkgdir}/usr/share/fcitx5/inputmethod"
	install -Dm755 "${srcdir}/${_appname}-settings" -t "${pkgdir}/usr/bin"
	install -Dm644 "${srcdir}/${_appname}-settings.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "${srcdir}/${_appname}-server.service" -t "${pkgdir}/usr/lib/systemd/user"
	install -d "${pkgdir}/usr/lib/systemd/user-preset"
	printf 'enable %s-server.service\n' "${_appname}" >"${pkgdir}/usr/lib/systemd/user-preset/50-${_appname}.preset"
}