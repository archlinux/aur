# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
# Contributor: Dimitris Kiziridis <ragouel at outlook dot com>
pkgname=parsify-desktop
_pkgname=Parsify
_appname="@${pkgname//-/}"
pkgver=2.1.0
_electronversion=21
pkgrel=1
pkgdesc="Next generation notepad-based calculator, built with extendibility and privacy in mind."
arch=('x86_64')
url='https://parsify.app'
_ghurl="https://github.com/parsify-dev/desktop"
license=('MIT')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	"electron${_electronversion}-bin"
)
source=(
	"${pkgname%-bin}-${pkgver}.deb::${_ghurl}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-amd64.deb"
	"${pkgname%-bin}.js"
	"${pkgname%-bin}.sh"
)
sha256sums=('8b79efb5958a297c0aecadf03244152ae98b8bff62ac89bd0c54cb6e4ef3d589'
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
	_search_dir="${1:-$srcdir}"; _app_name="${pkgname}"
	while IFS= read -r -d '' _icon; do
		_icon_ext=${_icon##*.}; _icon_size=scalable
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
		s/@appname@/${pkgname}/g
	" "${srcdir}/${pkgname}.sh"
	bsdtar -xf "${srcdir}/data."*
	_app_dir="$(_get_app_dir)"
	_check_electron_version
	sed -i -e "
		s/^Exec=.*/Exec=${pkgname} %U/g
		s/^Icon=.*/Icon=${pkgname}/g
	" "${srcdir}/usr/share/applications/${_appname}.desktop"
	_delete_other_arch_files
}
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"
	install -Dm644 "${srcdir}/${pkgname}.js" -t "${pkgdir}/usr/lib/${pkgname}/resources/"
	cp -a "${_app_dir}/resources/." "${pkgdir}/usr/lib/${pkgname}/resources/"
	_install_icons
	install -Dm644 "${srcdir}/usr/share/applications/${_appname}.desktop" "${pkgdir}/usr/share/applications/${pkgname}.desktop"
	install -Dm644 "${srcdir}/opt/${_pkgname}/"LICENSE* -t "${pkgdir}/usr/share/licenses/${pkgname}"
}