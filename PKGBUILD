# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=lynxhub-bin
_pkgname=LynxHub
_debname="ai.kindabrazy.${pkgname%-bin}"
pkgver=3.7.0
_electronversion=45
pkgrel=1
pkgdesc="Cross-platform, extensible terminal/browser for AI management."
arch=(
	'aarch64'
	'x86_64'
)
url="https://lynxhub.app"
_ghurl="https://github.com/KindaBrazy/LynxHub"
license=('AGPL-3.0-only')
conflicts=("${pkgname%-bin}")
provides=("${pkgname%-bin}=${pkgver}")
depends=(
	"electron${_electronversion}"
	'nodejs'
)
makedepends=(
	'imagemagick'
)
source=(
	"${pkgname%-bin}.js"
	"${pkgname%-bin}.sh"
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.deb::${_ghurl}/releases/download/V${pkgver}/${_pkgname}-V${pkgver}-linux_arm64.deb")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.deb::${_ghurl}/releases/download/V${pkgver}/${_pkgname}-V${pkgver}-linux_amd64.deb")
sha256sums=('a110ef36cd7a1bedb46b8d137f3a5e273d11c78cc1d24ce78983319ae70fa218'
            '739eaf5396ac7f1373d907904f068e8a10a18ef91af7c35ca05adbff46322c97')
sha256sums_aarch64=('1a4525dd2a178073e64eee1d7042b6a3d4fd1d93c382453a7a3af34ce1692c09')
sha256sums_x86_64=('1b01b4ebf819f3b4ac76ceeaa65d5c585c6d1326f164baca865694d13687c9e1')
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
_generate_icons() {
	local _src _dir _max _size
	_src="${srcdir}/usr/share/icons/hicolor/512x512/apps/${pkgname%-bin}.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%[fx:min(w,h)]' "$_src") || return 1
	for _size in 16 24 32 48 64 96 128 256 512 1024; do
		(( _size <= _max )) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "$_src" -background none -filter Lanczos \
			-resize "${_size}x${_size}^" -gravity center \
			-extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 \
			"${_dir}/${_size}x${_size}/apps/${pkgname%-bin}.png"
	done
}
_delete_other_arch_files() {
	local _re='darwin|macos|android|bsd|musl|loong|riscv|win32|ia32'
	if [[ ${CARCH} == aarch64 ]]; then
		_re+='|x64|amd64|x86_64'
	else
		_re+='|arm64|aarch64|armv7'
	fi
	find "$(_get_app_dir)" -mindepth 1 -regextype posix-extended \
		\( -iregex ".*/[^/]*(${_re})[^/]*\$" \
		-o -iregex '.*/resources/(app-update\.yml|default_app\.asar)$' \
		-o -iregex '.*/resources/(package-type|apparmor-profile)$' \
		\) -prune -exec rm -rf {} +
}
prepare() {
	sed -i -e "
		s/@electronversion@/${_electronversion}/g
		s/@appname@/${pkgname%-bin}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	bsdtar -xf "${srcdir}/data."*
	_check_electron_version
	sed -i -e "
		s/\/opt\/${_pkgname}\/${pkgname%-bin} --no-sandbox/${pkgname%-bin}/g
		s/ArtificialIntelligence/ArtificialIntelligence;Utility/g
	" "${srcdir}/usr/share/applications/${_debname}.desktop"
	_delete_other_arch_files
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm644 "${srcdir}/${pkgname%-bin}.js" -t "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "$(_get_app_dir)/resources/." "${pkgdir}/usr/lib/${pkgname%-bin}/"
	_generate_icons
	install -Dm644 "${srcdir}/usr/share/applications/${_debname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
}