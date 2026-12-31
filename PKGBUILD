# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=qoder-cn-bin
_pkgname=Qoder-CN
pkgver=0.6.13
_electronversion=43
pkgrel=1
pkgdesc="Qoder 全新形态，以编程智能体为核心引擎，从想法到实现，轻松搞定。"
arch=(
	'aarch64'
	'x86_64'
)
url="https://qoder.cn"
license=('LicenseRef-custom')
conflicts=("${pkgname%-bin}")
provides=("${pkgname%-bin}=${pkgver}")
depends=(
	"electron${_electronversion}"
	'libsecret'
	'nodejs'
	'python'
)
optdepends=(
	'bash'
	'zsh'
)
options=(
	'!emptydirs'
	'!strip'
)
source=(
	"LICENSE.html"
	"${pkgname%-bin}.js"
	"${pkgname%-bin}.sh"
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.deb::https://qoder-app.oss-cn-beijing.aliyuncs.com/qoder-app/releases/latest/${_pkgname}-linux-arm64.deb")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.deb::https://qoder-app.oss-cn-beijing.aliyuncs.com/qoder-app/releases/latest/${_pkgname}-linux-amd64.deb")
sha256sums=('64a79bddff14167a290d3547d7b4bd00cf693be6d11fb6b7018bca9d9d778ab4'
            '6f8669417f05944feb8fec340e66e6bef82c13fd85c24fbeb8edb937379bce18'
            '4a62f997517b2b81c28749c9a7d54442d66fb11de1aebe80af0880851d9b012f')
sha256sums_aarch64=('780a2c0b7ecbc3d27e5275b14d21b610bf592d572955ba43252f9b3e981b98ed')
sha256sums_x86_64=('5ff3420707bcc4fa4e0ddb42d53500334a42b56b2eb0f765f1d2f11d5fe1d6e2')
pkgver() {
	cat "${srcdir}/.pkgver" 2>/dev/null || echo "${pkgver}"
}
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
	bsdtar -xf "${srcdir}/control."*
	sed -nE 's/^Version:[[:space:]]*([0-9]+:)?([0-9]+(\.[0-9]+)*).*/\2/p' "${srcdir}/control" | head -n1 > "${srcdir}/.pkgver"
	bsdtar -xf "${srcdir}/data."*
	_app_dir="$(_get_app_dir)"
	_check_electron_version
	sed -i "s/^Exec=.*/Exec=${pkgname%-bin} %U/g" "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop"
	_delete_other_arch_files
}
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm644 "${srcdir}/${pkgname%-bin}.js" -t "${pkgdir}/usr/lib/${pkgname%-bin}/resources/"
	cp -a "${_app_dir}/resources/." "${pkgdir}/usr/lib/${pkgname%-bin}/resources/"
	install -Dm755 -d "${pkgdir}/usr/lib/${pkgname%-bin}/lib"
	ln -sf "/usr/lib/${pkgname%-bin}/app.asar.unpacked/node_modules/@img/sharp-libvips-linux-x64/lib/libvips-cpp.so.8.17.3" \
		"${pkgdir}/usr/lib/${pkgname%-bin}/lib/libvips-cpp.so.8.17.3"
	install -Dm644 "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
	_install_icons
	install -Dm644 "${srcdir}/LICENSE.html" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}