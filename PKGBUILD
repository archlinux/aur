# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=canvast-bin
_pkgname=Canvast
pkgver=1.3.0
pkgrel=1
pkgdesc="Your references, drawings and notes, in one place. A creative workspace on an endless canvas: reference boards, vector drawing, comics, a library of your files and linked notes. Offline: one HTML file or a desktop app, no account, no network."
arch=(
	'aarch64'
	'x86_64'
)
url="https://github.com/emarpiee/canvast"
license=('GPL-3.0-only')
conflicts=("${pkgname%-bin}")
provides=("${pkgname%-bin}=${pkgver}")
source=(
	"${pkgname%-bin}.js"
	"${pkgname%-bin}.sh"
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.deb::${url}/releases/download/v${pkgver}/${pkgname%-bin}-${pkgver}-aarch64.deb")
source_x86_64=("${pkgname%-bin}-${pkgver}-amd64.deb::${url}/releases/download/v${pkgver}/${pkgname%-bin}-${pkgver}-x86_64.deb")
sha256sums=('a110ef36cd7a1bedb46b8d137f3a5e273d11c78cc1d24ce78983319ae70fa218'
            '739eaf5396ac7f1373d907904f068e8a10a18ef91af7c35ca05adbff46322c97')
sha256sums_aarch64=('43843db28f12af00e8584813d6fd9291f6e56a12315df7d2ef398141c04bfcfb')
sha256sums_x86_64=('9db5250e15ca05ef151c330cf8837ebbea98abdcbcdc4310bd4db5b158c49b8b')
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
makedepends+=('imagemagick')
_generate_icons() {
	local _src="${srcdir}/usr/share/icons/hicolor/512x512/apps/${pkgname%-bin}.png" _max _size
	local _dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%[fx:min(w,h)]' "$_src") || return 1
	for _size in 16 24 32 48 64 96 128 256 512 1024; do
		(( _size <= _max )) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "$_src" -background none -filter Lanczos -resize "${_size}x${_size}^" \
			-gravity center -extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 "${_dir}/${_size}x${_size}/apps/${pkgname%-bin}.png"
	done
}
prepare() {
	bsdtar -xf "${srcdir}/data."*
	_app_dir="$(_get_app_dir)"
	sed -i "s/^Exec=.*/Exec=${pkgname%-bin} %U/g" "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop"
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
	_generate_icons
	install -Dm644 "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
}