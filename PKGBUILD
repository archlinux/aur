# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
_appname=dashplayer
pkgname="${_appname//hp/h-p}-bin"
_pkgname=DashPlayer
pkgver=7.6.0
_electronversion=45
pkgrel=1
pkgdesc="A video player designed specifically for English learning.一款专为英语学习打造的视频播放器"
arch=('x86_64')
url="https://dash-player.solidspoon.xyz/"
_ghurl="https://github.com/solidSpoon/DashPlayer"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	"electron${_electronversion}"
	'ffmpeg'
	'yt-dlp'
)
source=(
	"${pkgname%-bin}-${pkgver}.deb::${_ghurl}/releases/download/v${pkgver}/${_appname}_${pkgver}_amd64.deb"
	"LICENSE-${pkgver}::https://raw.githubusercontent.com/solidSpoon/DashPlayer/v${pkgver}/LICENSE"
	"${pkgname%-bin}.js"
	"${pkgname%-bin}.sh"
)
sha256sums=('31bd2a7d903ceaa43035e0714f6997223ac7340fafaa3a8e321f91e47d171098'
			'8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef'
			'6f8669417f05944feb8fec340e66e6bef82c13fd85c24fbeb8edb937379bce18'
			'4a62f997517b2b81c28749c9a7d54442d66fb11de1aebe80af0880851d9b012f')
_get_app_dir() {
	find "${srcdir}" -type f -name resources.pak ! -path '*/node_modules/*' \
		-exec sh -c '[ -d "${1%/*}/resources" ] && printf "%s\n" "${1%/*}"' _ {} \; -quit 2>/dev/null
}
_check_electron_version() {
	_electronbin=$(find "${_app_dir}" -maxdepth 1 -type f -executable -printf '%s %p\n' | sort -nr | head -1 | cut -d' ' -f2-)
	[[ -n "$_electronbin" ]] && _ev=$(strings "$_electronbin" | grep -oP 'Electron/\K[0-9]+' | head -1) || _ev=
	[[ -z "$_ev" ]] && { echo -e "\033[1;31mNON-ELECTRON SOFTWARE DETECTED\033[0m"; return; }
	[[ "$_ev" != "$_electronversion" ]] && { echo -e "Electron version mismatch: \033[1;31m${_ev}\033[0m (declared \033[1;32m${_electronversion}\033[0m); update _electronversion and regenerate .SRCINFO"; error "aborting"; exit 1; }
	echo -e "Electron version: \033[1;32m${_ev}\033[0m"
}
_delete_other_arch_files() {
	_arch_regex='darwin|macos|osx|android|bsd|musl|loong|riscv|win32|win64|ia32'; _target_dir="${_app_dir}/resources"
	[[ ${CARCH:-} == aarch64 ]] && _arch_regex+='|x64|amd64|x86_64' || _arch_regex+='|arm64|aarch64|armv[67]l?'
	_regex_full=".*/([^/]*[^[:alnum:]])?(${_arch_regex})([^[:alnum:]].*)?$"
	find "${_target_dir}" -mindepth 1 -regextype posix-extended \
		\( -ipath '*/assets/*' -o -ipath '*/icons/*' -o -ipath '*/locales/*' -o -ipath '*.appiconset*' -o -ipath '*.iconset*' \) -prune -o \
		\( \( -type d -o \( -type f \( -name '*.node' -o -name '*.so*' -o -name '*.dll' -o -name '*.dylib' -o -name '*.exe' -o -name '*.lib' \) \) \) -iregex "${_regex_full}" \
		-o \( -type f -iregex '.*/(app-update\.yml|default_app\.asar|package-type|apparmor-profile)$' -o -type f \( -iname '*.exe' -o -iname '*.dll' \) \) \) -prune -exec rm -rf -- {} +
}
_install_icons() {
	_search_dir="${1:-$srcdir}"
	_app_name="${pkgname%-bin}"
	while IFS= read -r -d '' _icon; do
		_icon_ext=${_icon##*.}
		_icon_size=scalable
		[[ $_icon_ext == png ]] && {
			_icon_size=$(od -An -tu4 --endian=big -j16 -N8 "$_icon" | awk '{print $1"x"$2}')
			[[ $_icon_size =~ ^[0-9]+x[0-9]+$ ]] || _icon_size=scalable
		}
		install -Dm644 "$_icon" "${pkgdir}/usr/share/icons/hicolor/${_icon_size}/apps/${_app_name}.${_icon_ext}"
	done < <(find "$_search_dir" \( -path '*icons/hicolor/*' -o -path '*/share/pixmaps/*' \) \
		-type f \( -name '*.png' -o -name '*.svg' \) -print0 2>/dev/null)
}
prepare() {
	sed -i -e "
		s/@electronversion@/${_electronversion}/g
		s/@appname@/${pkgname%-bin}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	bsdtar -xf "${srcdir}/data."*
	_app_dir="$(_get_app_dir)"
	_check_electron_version
	sed -i -e "
		s/Exec=${_appname}/Exec=${pkgname%-bin}/g
		s/Icon=${_appname}/Icon=${pkgname%-bin}/g
	" "${srcdir}/usr/share/applications/${_appname}.desktop"
	_delete_other_arch_files
}
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm644 "${srcdir}/${pkgname%-bin}.js" -t "${pkgdir}/usr/lib/${pkgname%-bin}/resources/"
	cp -a "${_app_dir}/resources/." "${pkgdir}/usr/lib/${pkgname%-bin}/resources/"
	install -Dm755 -d "${pkgdir}/usr/lib/${pkgname%-bin}/resources/lib"
	_file_list=(ffmpeg ffprobe yt-dlp)
	for _files in "${_file_list[@]}"; do
		ln -sf "/usr/bin/${_files}" "${pkgdir}/usr/lib/${pkgname%-bin}/resources/lib/${_files}"
	done
	_install_icons
	install -Dm644 "${srcdir}/usr/share/applications/${_appname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}