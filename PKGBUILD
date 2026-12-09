# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=dialogcraft-bin
_pkgname=Dialogcraft
pkgver=1.1.0
_electronversion=25
pkgrel=1
pkgdesc="An application built to interact seamlessly with the OpenRouter API. It provides a user-friendly interface to manage and control your conversations with AI models, all from the comfort of your PC."
arch=('x86_64')
url="https://github.com/Hayden2018/dialogcraft"
license=('MIT')
conflicts=("${pkgname%-bin}")
provides=("${pkgname%-bin}=${pkgver}")
depends=(
	"electron${_electronversion}-bin"
)
source=(
	"${pkgname%-bin}-${pkgver}.deb::${url}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_amd64.deb"
	"${pkgname%-bin}.js"
	"${pkgname%-bin}.sh"
)
sha256sums=('5858f06c26286f6fee820ff10188d6ff3b440448331a59ca610536d0e13b94f1'
			'a110ef36cd7a1bedb46b8d137f3a5e273d11c78cc1d24ce78983319ae70fa218'
			'739eaf5396ac7f1373d907904f068e8a10a18ef91af7c35ca05adbff46322c97')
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
makedepends+=('imagemagick')
_generate_icons() {
	local _src _dir _max _size
	_src="${srcdir}/usr/share/pixmaps/${pkgname%-bin}.png"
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
	_delete_other_arch_files
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm644 "${srcdir}/usr/lib/${pkgname%-bin}/resources/app.asar" -t "${pkgdir}/usr/lib/${pkgname%-bin}"
	_generate_icons
	install -Dm644 "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "${srcdir}/usr/share/doc/${pkgname%-bin}/copyright" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}