# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=ptah-bin
_pkgname=Ptah
pkgver=2.1.2
pkgrel=1
pkgdesc="An Electron desktop for Claude, Codex, and the coding CLIs already on your machine."
arch=('x86_64')
url="https://ptah.live"
_ghurl="https://github.com/Hive-Academy/PtahCode"
license=('MIT')
conflicts=("${pkgname%-bin}")
provides=("${pkgname%-bin}=${pkgver}")
depends=(
	'claude-code'
	'nodejs'
	'ripgrep'
	'openai-codex'
	'zsh'
	'ffmpeg'
)
source=(
	"${pkgname%-bin}-${pkgver}.deb::${_ghurl}/releases/download/electron-v${pkgver}/${pkgname%-bin}-desktop_${pkgver}_amd64.deb"
	"LICENSE-${pkgver}.md::https://raw.githubusercontent.com/Hive-Academy/PtahCode/electron-v${pkgver}/LICENSE.md"
	"${pkgname%-bin}.js"
	"${pkgname%-bin}.sh"
)
options=(
	'!strip'
	'!emptydirs'
)
sha256sums=('fabde6e520ddf270107c535d119e3a83fcdfe13824d2c98a15ae193a61603eb7'
            '5ab364f1934f7d5fb85fc140fa353f2b319cc70a5d2a4732287e5bcd0501d636'
            'a110ef36cd7a1bedb46b8d137f3a5e273d11c78cc1d24ce78983319ae70fa218'
            '739eaf5396ac7f1373d907904f068e8a10a18ef91af7c35ca05adbff46322c97')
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
	_app_dir="$(_get_app_dir)"
	sed -i "s/^Exec=.*/Exec=${pkgname%-bin} %U/g" "${srcdir}/usr/share/applications/${pkgname%-bin}-desktop.desktop"
	_delete_other_arch_files
	ln -sf "/usr/bin/claude" "${_app_dir}/resources/app.asar.unpacked/node_modules/@anthropic-ai/claude-agent-sdk-linux-x64/claude"
	ln -sf "/usr/bin/rg" "${_app_dir}/resources/app.asar.unpacked/node_modules/@cursor/sdk-linux-x64/bin/rg"
	ln -sf "/usr/bin/ffmpeg" "${_app_dir}/resources/app.asar.unpacked/node_modules/ffmpeg-static/ffmpeg"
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
	install -Dm644 "${srcdir}/usr/share/applications/${pkgname%-bin}-desktop.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	install -Dm644 "${srcdir}/LICENSE-${pkgver}.md" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
}