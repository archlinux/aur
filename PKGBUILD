# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=podgents-bin
_pkgname=PodGents
pkgver=0.1.0.11
pkgrel=1
pkgdesc="Turn your coding agents into a team that ships. Source-available, self-hosted multi-agent workspace."
arch=(
	'aarch64'
	'x86_64'
)
url="https://podgents.com"
_ghurl="https://github.com/podgents/podgents"
license=("LicenseRef-${_pkgname}")
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'nodejs'
)
source=(
	"LICENSE-${pkgver}::https://raw.githubusercontent.com/podgents/podgents/v${pkgver}/LICENSE"
	"${pkgname%-bin}.js"
	"${pkgname%-bin}.sh"
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.AppImage::${_ghurl}/releases/download/v${pkgver}/PodGents-0.1.0-10-linux-arm64.AppImage")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.AppImage::${_ghurl}/releases/download/v${pkgver}/${_pkgname}-0.1.0-10-linux-x86_64.AppImage")
sha256sums=('6654c2bc00173d62379a14f7e57afa260f4442e75380b500444705abdf9e0e3e'
            'a110ef36cd7a1bedb46b8d137f3a5e273d11c78cc1d24ce78983319ae70fa218'
            '739eaf5396ac7f1373d907904f068e8a10a18ef91af7c35ca05adbff46322c97')
sha256sums_aarch64=('5cbf10fbafdf7294e8b4e18bed9ff3202a53f99514abef58790f8135ae44e2db')
sha256sums_x86_64=('f953b3f593ab616c9f4f2cca4833578ff1203582eaeb67bf3d145f8a51915772')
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
	local _src="${_app_dir}/usr/share/icons/hicolor/1024x1024/apps/${pkgname%-bin}-desktop.png" _max _size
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
	chmod +x "${srcdir}/${pkgname%-bin}-${pkgver}-${CARCH}.AppImage"
	rm -rf "${srcdir}/squashfs-root"
	"${srcdir}/${pkgname%-bin}-${pkgver}-${CARCH}.AppImage" --appimage-extract > /dev/null
	_app_dir="$(_get_app_dir)"
	sed -i -e "
		s/^Exec=.*/Exec=${pkgname%-bin} %U/g
		s/^Icon=.*/Icon=${pkgname%-bin}/g
	" "${_app_dir}/${pkgname%-bin}-desktop.desktop"
	_delete_other_arch_files
	find "${_app_dir}/resources" -type d -exec chmod 755 {} +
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
	install -Dm644 "${_app_dir}/${pkgname%-bin}-desktop.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}