# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
# Maintainer: david4958606 <david.wang at sakisakura dot moe>
_pkgname=mihomo-party
pkgname=clash-party-bin
_appname='Clash Party'
pkgver=2.0.6
_electronversion=43
pkgrel=2
pkgdesc=":electron: Another Mihomo GUI."
arch=(
	'aarch64'
	'x86_64'
)
url="https://clashparty.org/"
_ghurl="https://github.com/mihomo-party-org/clash-party"
license=('GPL-3.0-only')
conflicts=(
	"${_pkgname}"
	"${_pkgname}-bin"
	"${_pkgname}-git"
	"${pkgname%-bin}"
	"${pkgname%-bin}-git"
)
provides=("clash-party=${pkgver}")
depends=(
	"electron${_electronversion}"
)
makedepends=(
	'asar'
)
optdepends=(
	'libappindicator: Allow clash-party to extend a menu via Ayatana indicators in Unity, KDE or Systray'
	'libayatana-appindicator'
)
source=(
	"${pkgname%-bin}.js"
	"${pkgname%-bin}.sh"
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.deb::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}-linux-${pkgver}-arm64.deb")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.deb::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}-linux-${pkgver}-amd64.deb")
sha256sums=('6f8669417f05944feb8fec340e66e6bef82c13fd85c24fbeb8edb937379bce18'
            '4a62f997517b2b81c28749c9a7d54442d66fb11de1aebe80af0880851d9b012f')
sha256sums_aarch64=('6414c3cde0c422ac09be8671eb62b72ff078cd715a54f151b894940cda7cdaff')
sha256sums_x86_64=('fa193b553f90bc1d547db0c5cd4c8cd44f47f234e63c37b20ad769788b18901d')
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
	local _dst="${pkgdir}/usr/share/icons/hicolor" _app="${pkgname%-bin}" _icon _ext _size _w _h
	while IFS= read -r -d '' _icon; do
		_ext=${_icon##*.}; _size=scalable
		[[ $_ext == png ]] && read -r _w _h < <(od -An -tu4 --endian=big -j16 -N8 "$_icon") &&
			[[ $_w =~ ^[0-9]+$ && $_h =~ ^[0-9]+$ ]] && _size="${_w}x${_h}"
		install -Dm644 "$_icon" "${_dst}/${_size}/apps/${_app}.${_ext}"
	done < <(find "${1:-$srcdir}" \( -path '*icons/hicolor/*' -o -path '*/share/pixmaps/*' \) \
		-type f \( -name '*.png' -o -name '*.svg' \) -print0 2>/dev/null)
}
prepare() {
	sed -i -e "
		s/@electronversion@/${_electronversion}/g
		s/@appname@/${pkgname%-bin}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	bsdtar -xf "${srcdir}/data."*
	sed -i -e "
		s/^Exec=.*/Exec=${pkgname%-bin} %U/g
		s/^Icon=.*/Icon=${pkgname%-bin}/g
		s/^Categories=.*/Categories=Network;/g
	" "${srcdir}/usr/share/applications/${_pkgname}.desktop"
	_app_dir="$(_get_app_dir)"
	_check_electron_version
	asar e "${_app_dir}/resources/app.asar" "${srcdir}/app.asar.unpacked"
	sed -i -e "
		s/Name=${_pkgname}/Name=${_appname}/g
		s/Exec=\${exePath()}/Exec=${pkgname%-bin}/g
		s/Icon=${_pkgname}/Icon=${pkgname%-bin}/g
	" "${srcdir}/app.asar.unpacked/out/main/index.js"
	asar p "${srcdir}/app.asar.unpacked" "${_app_dir}/resources/app.asar"
	_delete_other_arch_files
}
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm644 "${srcdir}/${pkgname%-bin}.js" -t "${pkgdir}/usr/lib/${pkgname%-bin}/resources/"
	cp -a "${_app_dir}/resources/." "${pkgdir}/usr/lib/${pkgname%-bin}/resources/"
	_install_icons
	install -Dm644 "${srcdir}/usr/share/applications/${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	install -Dm644 "${srcdir}/usr/share/mime/packages/${_pkgname}.xml" "${pkgdir}/usr/share/mime/packages/${pkgname%-bin}.xml"
}