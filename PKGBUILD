# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=loomy-bin
_pkgname=Loomy
_debname="cn.xunfei.${pkgname%-bin}.otohime"
pkgver=2.0.0.0
_electronversion=42
pkgrel=1
pkgdesc="Third-party Linux client for Loomy.第三方Loomy Linux 客户端.Loomy，你的AI工作搭子。不只是听指令的助手，更会主动理解你、帮助你，将你的想法实现并交付。"
arch=(
	'aarch64'
	'x86_64'
)
url="https://loomy.xunfei.cn"
_dlurl="https://github.com/kota-rina3/hokeshi"
license=('LicenseRef-loomy')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	"electron${_electronversion}"
	'nodejs'
	'perl'
	'bun'
	'python'
	'python-packaging'
	'python-fonttools'
)
source=(
	"LICENSE.html::${url}/docs/Safe/Loomy-user"
	"${pkgname%-bin}.js"
	"${pkgname%-bin}.sh"
)
options=(
	'!strip'
	'!emptydirs'
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.deb::${_dlurl}/releases/download/${_pkgname}${pkgver}/${_debname}_${pkgver}_arm64.deb")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.deb::${_dlurl}/releases/download/${_pkgname}${pkgver}/${_debname}_${pkgver}_amd64.deb")
sha256sums=('a365dc79b8eb7be0ee7df19fd2758e37e866887f716b864a244b3af199f2ccb9'
            'a110ef36cd7a1bedb46b8d137f3a5e273d11c78cc1d24ce78983319ae70fa218'
            '739eaf5396ac7f1373d907904f068e8a10a18ef91af7c35ca05adbff46322c97')
sha256sums_aarch64=('b1bb34f2076d797d66a696eb290768216c69b9d0742896c197fb44e80b33dbcc')
sha256sums_x86_64=('456457c3f814a4082bf6b54d509c604dfb414e6db7d5e78f47b9e8ab8ed9ecf3')
_get_app_dir() {
	find "${srcdir}" -type f -name "resources.pak" ! -path "*/node_modules/*" -printf '%h\n' 2>/dev/null \
		| while read -r d; do [[ -d "${d}/resources" ]] && { echo "$d"; return 0; }; done
}
_check_electron_version() {
	local _v; _v=$(strings "$(find "$(_get_app_dir)" -maxdepth 1 -type f \
		-executable -printf '%s %p\n' | sort -nr | head -1 | cut -d' ' -f2-)" \
		| grep -oP 'Electron/\K[0-9]+' | head -1)
	[[ -z "$_v" ]] && { echo -e "\033[1;33mNote: Could not check version.\033[0m"; return; }
	(( _v == _electronversion )) && c=32 || c=31
	echo -e "Electron version: \033[1;${c}m$_v$([[ $c -eq 31 ]] && echo " (expected $_electronversion)")\033[0m"
}
_install_icons() {
	local _s="${1:-$srcdir}" _n="${pkgname%-bin}" _i _e _z
	while IFS= read -r -d '' _i; do
		_e=${_i##*.}
		_z=scalable
		[[ $_e == png ]] && _z=$(od -An -tu4 --endian=big -j16 -N8 "$_i" | awk '{print $1"x"$2}')
		[[ $_z =~ ^[0-9]+x[0-9]+$ ]] || _z=scalable
		install -Dm644 "$_i" "${pkgdir}/usr/share/icons/hicolor/$_z/apps/$_n.$_e"
	done < <(find "$_s" \( -path '*icons/hicolor/*' -o -path '*/share/pixmaps/*' \) \
		-type f \( -name '*.png' -o -name '*.svg' \) -print0 2>/dev/null)
}
_delete_other_arch_files() {
	local a r='darwin|macos|osx|android|bsd|musl|loong|riscv|win32|win64|ia32' x; a="$(_get_app_dir)"
	[[ -d $a/resources ]] && a+=/resources
	[[ ${CARCH:-} == aarch64 ]] && r+='|x64|amd64|x86_64' || r+='|arm64|aarch64|armv[67]l?'
	x=".*/([^/]*[^[:alnum:]])?($r)([^[:alnum:]].*)?$"
	find "$a" -mindepth 1 -regextype posix-extended \
		\( -ipath '*/src/adapters/sandbox/macos' -o -ipath '*/assets/*' -o -ipath '*/icons/*' -o -ipath '*/locales/*' -o -ipath '*.appiconset*' -o -ipath '*.iconset*' \) -prune -o \
		\( \( -type d -o \( -type f \( -name '*.node' -o -name '*.so*' -o -name '*.dll' -o -name '*.dylib' -o -name '*.exe' -o -name '*.lib' \) \) \) -iregex "$x" \
		-o \( -type f -iregex '.*/resources/(app-update\.yml|default_app\.asar|package-type|apparmor-profile)$' \) \) -prune -exec rm -rf -- {} +
}
prepare() {
	sed -i -e "
		s/@electronversion@/${_electronversion}/g
		s/@appname@/${pkgname%-bin}/g
	" "${srcdir}/${pkgname%-bin}.sh" "${srcdir}/${pkgname%-bin}.js"
	bsdtar -xf "${srcdir}/data."*
	_check_electron_version
	sed -i -e "
		s|^Exec=.*|Exec=${pkgname%-bin} %U|
		s|^Icon=.*|Icon=${pkgname%-bin}|
		s|^MimeType=.*|MimeType=x-scheme-handler/${pkgname%-bin};x-scheme-handler/${pkgname%-bin}-desktop;|
	" "${srcdir}/opt/apps/${_debname}/entries/applications/${_pkgname}.desktop"
	_delete_other_arch_files
	local _a; _a="$(_get_app_dir)/resources/app/src/adapters"
	sed -i "s/for (const host of \['127\.0\.0\.1', '::1'\])/for (const host of ['127.0.0.1'])/" \
		"${_a}/models/model-proxy.js" "${_a}/sandbox/broker/file-broker.js" "${_a}/sandbox/network/network-proxy.js"
	sed -i "s/restricted ? \['127\.0\.0\.1', '::1'\] : \['127\.0\.0\.1'\]/['127.0.0.1']/" \
		"${_a}/tools/local-tool-bridge.js"
	local _n; _n=$(grep -rh "for (const host of \['127\.0\.0\.1'\]" "${_a}" | wc -l)
	(( _n == 4 )) || { echo "loomy: IPv6 dual-bind patch hit ${_n}/4 listeners; upstream layout changed" >&2; return 1; }
	local _m; _m="$(_get_app_dir)/resources/app/electron/main.js"
	if ! grep -Fq 'resources/icons/loomy-linux.png' "${_m}"; then
		[[ $(grep -Fc 'resources/icons/loomy.ico' "${_m}") == 1 ]] \
			|| { echo "loomy: main window icon line not found exactly once; upstream layout changed" >&2; return 1; }
		local _e=''
		if head -n1 "${_m}" | grep -q $'\r'; then _e=$'\r'; fi
		sed -i "\|resources/icons/loomy\.ico|s|.*|&\n      ...(process.platform === 'linux' ? { icon: path.join(app.getAppPath(), 'resources/icons/loomy-linux.png') } : {}),${_e}|" "${_m}"
	fi
	[[ $(grep -Fc 'resources/icons/loomy-linux.png' "${_m}") == 1 ]] \
		|| { echo "loomy: Linux window icon patch failed; upstream layout changed" >&2; return 1; }
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	sed -i '/^export _APPDIR=/a export PATH="${_APPDIR}/bin:${PATH}"' "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm644 "${srcdir}/${pkgname%-bin}.js" -t "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "$(_get_app_dir)/resources/." "${pkgdir}/usr/lib/${pkgname%-bin}/"
	install -Dm644 "${srcdir}/opt/apps/${_debname}/entries/icons/hicolor/256x256/apps/${_pkgname}.png" \
		"${pkgdir}/usr/lib/${pkgname%-bin}/app/resources/icons/loomy-linux.png"
	install -d "${pkgdir}/usr/lib/${pkgname%-bin}/bin"
	cat > "${pkgdir}/usr/lib/${pkgname%-bin}/bin/xdg-settings" <<'EOF'
#!/bin/sh
case "$1 $2" in
	"set default-url-scheme-handler"|"check default-url-scheme-handler"|"get default-url-scheme-handler")
		XDG_CURRENT_DESKTOP=GNOME exec /usr/bin/xdg-settings "$@"
		;;
esac
exec /usr/bin/xdg-settings "$@"
EOF
	chmod 755 "${pkgdir}/usr/lib/${pkgname%-bin}/bin/xdg-settings"
	install -Dm644 "${srcdir}/opt/apps/${_debname}/entries/applications/${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	_install_icons
	for _f in "${pkgdir}"/usr/share/icons/hicolor/*/apps/${pkgname%-bin}.*; do
		[[ -f "$_f" ]] || continue
		ln -s "${_f##*/}" "${_f%/*}/loomy-desktop-v2.${_f##*.}"
	done
	install -Dm644 "${srcdir}/LICENSE.html" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}