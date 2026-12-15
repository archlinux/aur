# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=xterminal-bin
_pkgname=XTerminal
_aarch64_ver=5.12.18
_x86_64_ver=5.12.18
case "${CARCH}" in
	aarch64)	pkgver="${_aarch64_ver}"	;;
	x86_64)		pkgver="${_x86_64_ver}"		;;
esac
pkgrel=2
pkgdesc="Not only powerful SSH tools, but also local consoles, and more coming soon.不仅是强大的SSH工具,更提供本地控制台,以及更多即将推出的开发相关功能."
arch=(
	'aarch64'
	'x86_64'
)
url="https://www.xterminal.cn/"
license=('LicenseRef-custom')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
options=(
	'!emptydirs'
)
source=(
	"LICENSE.html"
	"${pkgname%-bin}.js"
	"${pkgname%-bin}.sh"
)
source_aarch64=("${pkgname%-bin}-${_aarch64_ver}-aarch64.deb::https://cdn-cn.xterminal.cn/downloads/${_pkgname}-${_aarch64_ver}-linux-arm64.deb")
source_x86_64=("${pkgname%-bin}-${_x86_64_ver}-x86_64.deb::https://cdn-cn.xterminal.cn/downloads/${_pkgname}-${_x86_64_ver}-linux-amd64.deb")
sha256sums=('8d08a959e0086a206ef3454cc0fc323454c73609cd764f102d8d2d076dafa0af'
            'a110ef36cd7a1bedb46b8d137f3a5e273d11c78cc1d24ce78983319ae70fa218'
            '739eaf5396ac7f1373d907904f068e8a10a18ef91af7c35ca05adbff46322c97')
sha256sums_aarch64=('411cd19650842d39f21e0c4e0ea1b16fb4459272393f8cb449730f4131a33732')
sha256sums_x86_64=('7d79c472764f9bb2df474ec0c11b7ff59265d8a5bc91d8ed5683738367c5d458')
_get_app_dir() {
	find "${srcdir}" -type f -name resources.pak ! -path '*/node_modules/*' \
		-exec sh -c '[ -d "${1%/*}/resources" ] && printf "%s\n" "${1%/*}"' _ {} \; -quit 2>/dev/null
}
_check_electron_version() {
	local _v
	_v=$(strings "$(find "${_app_dir}" -maxdepth 1 -type f -executable -printf '%s %p\n' | sort -nr | head -1 | cut -d' ' -f2-)" | grep -oP 'Electron/\K[0-9]+' | head -1)
	if [[ -n "$_v" ]]; then _electronversion=$_v; else echo "Electron version: ${_electronversion} (detection failed, using default)"; return; fi
	echo -e "Electron version: \033[1;32m${_electronversion}\033[0m"
}
_install_icons() {
	local _s="${1:-$srcdir}" _n="${pkgname%-bin}" _i _e _z
	while IFS= read -r -d '' _i; do
		_e=${_i##*.}
		_z=scalable
		[[ $_e == png ]] && _z=$(od -An -tu4 --endian=big -j16 -N8 "$_i" | \
			awk '{print $1"x"$2}')
		[[ $_z =~ ^[0-9]+x[0-9]+$ ]] || _z=scalable
		install -Dm644 "$_i" "${pkgdir}/usr/share/icons/hicolor/$_z/apps/$_n.$_e"
	done < <(find "$_s" \( -path '*icons/hicolor/*' -o -path '*/share/pixmaps/*' \) \
		-type f \( -name '*.png' -o -name '*.svg' \) -print0 2>/dev/null)
}
_delete_other_arch_files() {
	local r='darwin|macos|osx|android|bsd|musl|loong|riscv|win32|win64|ia32' x;
	[[ -d ${_app_dir}/resources ]] && a+=/resources
	[[ ${CARCH:-} == aarch64 ]] && r+='|x64|amd64|x86_64' || r+='|arm64|aarch64|armv[67]l?'
	x=".*/([^/]*[^[:alnum:]])?($r)([^[:alnum:]].*)?$"
	find "${_app_dir}" -mindepth 1 -regextype posix-extended \
		\( -ipath '*/assets/*' -o -ipath '*/icons/*' -o -ipath '*/locales/*' -o -ipath '*.appiconset*' -o -ipath '*.iconset*' \) -prune -o \
		\( \( -type d -o \( -type f \( -name '*.node' -o -name '*.so*' -o -name '*.dll' -o -name '*.dylib' -o -name '*.exe' -o -name '*.lib' \) \) \) -iregex "$x" \
		-o \( -type f -iregex '.*/resources/(app-update\.yml|default_app\.asar|package-type|apparmor-profile)$' \) \) -prune -exec rm -rf -- {} +
}
prepare() {
	bsdtar -xf "${srcdir}/data."*
	sed -i "s/^Exec=.*/Exec=${pkgname%-bin} %U/g" "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop"
	_app_dir="$(_get_app_dir)"
	_delete_other_arch_files
}
package() {
	_app_dir="$(_get_app_dir)"
	_check_electron_version
	depends+=("electron${_electronversion}")
	sed -i -e "
		s/@electronversion@/${_electronversion}/g
		s/@appname@/${pkgname%-bin}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm644 "${srcdir}/${pkgname%-bin}.js" -t "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "${_app_dir}/resources/." "${pkgdir}/usr/lib/${pkgname%-bin}/"
	_install_icons
	install -Dm644 "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "${srcdir}/LICENSE.html" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}