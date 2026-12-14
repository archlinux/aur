# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=vidbee-bin
_pkgname=VidBee
pkgver=2.6.1
pkgrel=1
pkgdesc="A free, open-source desktop app that turns video and audio into an organized, searchable library. Download media from 1000+ supported sites or import local files."
arch=('x86_64')
url="https://vidbee.org/"
_ghurl="https://github.com/nexmoe/VidBee"
license=('MIT')
conflicts=("${pkgname%-bin}")
provides=("${pkgname%-bin}=${pkgver}")
depends=(
	'ffmpeg'
	'yt-dlp'
	'deno'
	'nodejs'
)
options=(
	'!emptydirs'
	'!strip'
)
source=(
	"${pkgname%-bin}-${pkgver}.deb::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_amd64.deb"
	"LICENSE-${pkgver}::https://raw.githubusercontent.com/nexmoe/VidBee/v${pkgver}/LICENSE"
	"${pkgname%-bin}.js"
	"${pkgname%-bin}.sh"
)
sha256sums=('8be04e734b3d2a2b9bd85bff325aa9226dd42bc80f8e08e485e7483c941f9d4c'
			'5cde322cd1fd10c409c8597eed127a08baa6c73b9430312de1aeb05f1dbb4953'
			'a110ef36cd7a1bedb46b8d137f3a5e273d11c78cc1d24ce78983319ae70fa218'
			'739eaf5396ac7f1373d907904f068e8a10a18ef91af7c35ca05adbff46322c97')
_get_app_dir() {
	find "${srcdir}" -type f -name "resources.pak" ! -path "*/node_modules/*" -printf '%h\n' 2>/dev/null \
		| while read -r d; do [[ -d "${d}/resources" ]] && { echo "$d"; return 0; }; done
}
_check_electron_version() {
	local _v
	_v=$(strings "$(find "$(_get_app_dir)" -maxdepth 1 -type f -executable -printf '%s %p\n' | sort -nr | head -1 | cut -d' ' -f2-)" | grep -oP 'Electron/\K[0-9]+' | head -1)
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
	local _archrem
	_archrem=$([[ "${CARCH}" == "aarch64" ]] && echo x64 || echo arm)
	find "$(_get_app_dir)" -mindepth 1 -type d \
		\( -name '*darwin*' -o -name '*android*' -o -name "*bsd*" -o -name "*musl*" -o -name "*loong*" -o -name "*riscv*" -o -name 'win32*' -o -name "*ia32*" -o -name "*${_archrem}*" \) \
		-prune -exec rm -rf {} +
	find "$(_get_app_dir)" -mindepth 1 -type f \
		\( -name '*darwin*.node' -o -name '*android*.node' -o -name 'win32*.node' -o -name "*ia32*.node" -o -name "*${_archrem}*.node" \) \
		-prune -exec rm -rf {} +
	rm -rf "$(_get_app_dir)/resources/default_app.asar"
}
prepare() {
	bsdtar -xf "${srcdir}/data."*
	sed -i "s/^Exec=*./Exec=${pkgname%-bin} %U/g" "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop"
	_delete_other_arch_files
	ln -sf "/usr/bin/ffmpeg" "$(_get_app_dir)/resources/resources/ffmpeg/ffmpeg"
	ln -sf "/usr/bin/ffprobe" "$(_get_app_dir)/resources/resources/ffmpeg/ffprobe"
	ln -sf "/usr/bin/yt-dlp" "$(_get_app_dir)/resources/resources/yt-dlp_linux"
	ln -sf "/usr/bin/deno" "$(_get_app_dir)/resources/resources/deno"
}
package() {
	_check_electron_version
	depends+=("electron${_electronversion}")
	sed -i -e "
		s/@electronversion@/${_electronversion}/g
		s/@appname@/${pkgname%-bin}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm644 "${srcdir}/${pkgname%-bin}.js" -t "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "$(_get_app_dir)/resources/." "${pkgdir}/usr/lib/${pkgname%-bin}/"
	_install_icons
	install -Dm644 "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}