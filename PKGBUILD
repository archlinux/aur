# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
_appname=qingjian
pkgname="fcitx5-${_appname}-bin"
pkgver=0.4.0
pkgrel=1
pkgdesc="青简输入法 Linux/Fcitx5 官方支持版（Rust Server + Fcitx5 插件 + 离线数据模型）"
arch=('x86_64')
url="https://qingjian.app"
_ghurl="https://github.com/qingjian-team/qingjian"
license=('GPL-3.0-or-later')
conflicts=("${pkgname%-bin}")
provides=("${pkgname%-bin}=${pkgver}")
makedepends=('python')
depends=(
	'fcitx5'
	'openssl-3'
	'hicolor-icon-theme'
	'glibc'
	'fcitx5-gtk'
	'fcitx5-qt'
	'fcitx5-configtool'
)
options=(
	'!strip'
)
source=(
	"${pkgname%-bin}-${pkgver}.tar.gz::${_ghurl}/releases/download/v${pkgver}/${_appname}-${pkgver}-linux-x86_64.tar.gz"
	"${_appname}-server.service"
)
install="${pkgname%-bin}.install"
sha256sums=('8f445f571b70524dc6d1decedce90aada7d17206fa84c35494e4e98d33aa0fc3'
            'b543cdc876b02e14602fb84399afbcd1a57add840b10d8b1ce532099ad8b3516')
_get_app_dir() {
	find "${srcdir}" -type f -name "install.sh" -printf '%h\n' 2>/dev/null \
		| while read -r d; do [[ -d "${d}/target" ]] && { echo "$d"; return 0; }; done
}
_generate_icons() {
	local _src="$(_get_app_dir)/assets/icon/linux/hicolor/256x256/apps/qingjian.png" _s _max _last=0 _sizes=()
	_max=$(magick identify -format '%[fx:min(w,h)]' "${_src}") || return 1
	for (( _s=16; _s<=_max; _s*=2 )); do
		_sizes+=("$_s"); _last=$_s; (( _s<=64 && _s*3/2<=_max )) && { _sizes+=("$((_s*3/2))"); _last=$((_s*3/2)); }
	done
	for _s in "${_sizes[@]}"; do
		install -d "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps"; magick "${_src}" -background none -filter Lanczos -resize "${_s}x${_s}^" -gravity center -extent "${_s}x${_s}" -strip -define png:compression-level=9 "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps/${_appname}.png"
	done
}
package() {
	install -Dm755 "$(_get_app_dir)/bin/"* -t "${pkgdir}/usr/bin"
	install -Dm755 "$(_get_app_dir)/lib/${_appname}.so" -t "${pkgdir}/usr/lib/fcitx5"
	install -Dm644 "$(_get_app_dir)/apps/linux/fcitx5/data/addon/${_appname}.conf" -t "${pkgdir}/usr/share/fcitx5/addon"
	install -Dm644 "$(_get_app_dir)/apps/linux/fcitx5/data/inputmethod/${_appname}.conf" -t "${pkgdir}/usr/share/fcitx5/inputmethod"
	install -Dm644 "$(_get_app_dir)/apps/settings/linux/${_appname}-settings.desktop" -t "${pkgdir}/usr/share/applications"
	_generate_icons
	python3 "$(_get_app_dir)/tools/release/models-fetch.py"
	python3 "$(_get_app_dir)/tools/release/dicts-fetch.py"
	python3 "$(_get_app_dir)/files.py" resources "${pkgdir}/usr/share/${_appname}/resources" --root "$(_get_app_dir)"
	install -Dm644 "${_appname}-server.service" -t "${pkgdir}/usr/lib/systemd/user"
	install -d "${pkgdir}/usr/lib/systemd/user-preset"
	printf 'enable %s-server.service\n' "${_appname}" \
		> "${pkgdir}/usr/lib/systemd/user-preset/50-${_appname}.preset"
}