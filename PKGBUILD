# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
_appname=trilium
pkgname="${_appname}next-bin"
_pkgname=TriliumNotes
pkgver=0.108.0
_electronversion=45
pkgrel=2
pkgdesc="Build your personal knowledge base with TriliumNext Notes."
arch=(
	'aarch64'
	'x86_64'
)
url="https://triliumnotes.org/"
_ghurl="https://github.com/TriliumNext/Trilium"
license=("AGPL-3.0-only")
provides=(
	"${_appname}"
	"${pkgname%-bin}=${pkgver}"
)
conflicts=(
	"${pkgname%-bin}"
	"${_appname}"
	"${_appname}-cn"
)
depends=(
	"electron${_electronversion}"
)
makedepends=(
	'imagemagick'
)
source=(
	"${pkgname%-bin}.js"
	"${pkgname%-bin}.sh"
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.deb::${_ghurl}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-linux-arm64.deb")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.deb::${_ghurl}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-linux-x64.deb")
sha256sums=('a110ef36cd7a1bedb46b8d137f3a5e273d11c78cc1d24ce78983319ae70fa218'
			'739eaf5396ac7f1373d907904f068e8a10a18ef91af7c35ca05adbff46322c97')
sha256sums_aarch64=('5fe692b097d162d96169bb00cae1aa0416219bc07c130534d8c5abdfd219f7bf')
sha256sums_x86_64=('6dce5218e90f116a755ba2eb407acee56e3a2fbb2aa40828c392f539047e3da4')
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
		_z=$(printf %s "${_i%/*}"|grep -oE '[0-9]+x[0-9]+(@[0-9]+x?)?|scalable'|tail -n1)
		[[ $_z ]] || { [[ $_e == svg ]] && _z=scalable || _z=$(od -An -tx1 -j16 -N8 "$_i" | {
			read -r a b c d e f g h; printf %dx%d "0x$a$b$c$d" "0x$e$f$g$h"; }); }
		[[ $_z =~ ^[0-9]+x[0-9]+(@[0-9]+x?)?$ || $_z == scalable ]]||_z=scalable
		install -Dm644 "$_i" "$pkgdir/usr/share/icons/hicolor/$_z/apps/$_n.$_e"
	done < <(find "$_s" \( -path '*/share/icons/*' -o -path '*/share/pixmaps/*' \
		-o -path '*entries/icons/*' \) -type f \( -name '*.png' -o -name '*.svg' \) -print0 2>/dev/null)
}
_delete_other_arch_files() {
	local _archrem; [[ ${CARCH} == aarch64 ]] && _archrem=x64 || _archrem=arm
	find "$(_get_app_dir)" -mindepth 1 -type d \
		\( -name '*darwin*' -o -name '*android*' -o -name "*bsd*" -o -name "*musl*" -o -name "*loong*" -o -name "*riscv*" -o -name 'win32*' -o -name "*ia32*" -o -name "*${_archrem}*" \) \
		-prune -exec rm -rf {} +
	find "$(_get_app_dir)" -mindepth 1 -type f \
		\( -name '*darwin*.node' -o -name '*android*.node' -o -name 'win32*.node' -o -name "*ia32*.node" -o -name "*${_archrem}*.node" \) \
		-prune -exec rm -rf {} +
	rm -rf "$(_get_app_dir)/resources/default_app.asar"
}
_generate_icons() {
	local _src="${srcdir}/usr/share/pixmaps/${_appname}.png" _s _max _last=0 _sizes=()
	_max=$(magick identify -format '%[fx:min(w,h)]' "${_src}") || return 1
	for (( _s=16; _s<=_max; _s*=2 )); do
		_sizes+=("$_s"); _last=$_s; (( _s<=64 && _s*3/2<=_max )) && { _sizes+=("$((_s*3/2))"); _last=$((_s*3/2)); }
	done
	for _s in "${_sizes[@]}"; do
		install -d "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps"; magick "${_src}" -background none -filter Lanczos -resize "${_s}x${_s}^" -gravity center -extent "${_s}x${_s}" -strip -define png:compression-level=9 "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps/${pkgname%-bin}.png"
	done
}
prepare() {
	sed -i -e "
		s/@electronversion@/${_electronversion}/g
		s/@appname@/${pkgname%-bin}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	bsdtar -xf "${srcdir}/data."*
	_check_electron_version
	sed -i "s/${_appname}/${pkgname%-bin}/g" "${srcdir}/usr/share/applications/${_appname}.desktop"
	_delete_other_arch_files
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm644 "${srcdir}/${pkgname%-bin}.js" -t "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "$(_get_app_dir)/resources/." "${pkgdir}/usr/lib/${pkgname%-bin}/"
	install -Dm644 "${srcdir}/usr/share/applications/${_appname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	_generate_icons
	install -Dm644 "${srcdir}/usr/share/doc/${_appname}/copyright" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}