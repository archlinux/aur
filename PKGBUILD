# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=bar-lobby-bin
_pkgname=BeyondAllReason
pkgver=0.18.0
_electronversion=45
pkgrel=1
pkgdesc="A new WIP lobby for the RTS game Beyond All Reason."
arch=('x86_64')
url="https://beyond-all-reason.github.io/bar-lobby/"
_ghurl="https://github.com/beyond-all-reason/bar-lobby"
license=(
	'MIT'
	'CC-BY-NC-ND-4.0'
	'CC-BY-3.0'
	'CC-BY-SA-3.0'
	'CC0-1.0'
	'ISC'
	'OFL-1.0'
	'Unlicense'
	'LicenseRef-custom'
)
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	"electron${_electronversion}"
	'7zip'
)
source=(
	"${pkgname%-bin}-${pkgver}-${CARCH}.AppImage::${_ghurl}/releases/download/v${pkgver}/${_pkgname}-${pkgver}.AppImage"
	"LICENSE-CC-BY-3.0-${pkgver}.txt::https://raw.githubusercontent.com/beyond-all-reason/bar-lobby/v${pkgver}/LICENSES/CC-BY-3.0.txt"
	"LICENSE-CC-BY-NC-ND-4.0-${pkgver}.txt::https://raw.githubusercontent.com/beyond-all-reason/bar-lobby/v${pkgver}/LICENSES/CC-BY-NC-ND-4.0.txt"
	"LICENSE-CC-BY-SA-3.0-${pkgver}.txt::https://raw.githubusercontent.com/beyond-all-reason/bar-lobby/v${pkgver}/LICENSES/CC-BY-SA-3.0.txt"
	"LICENSE-CC0-1.0-${pkgver}.txt::https://raw.githubusercontent.com/beyond-all-reason/bar-lobby/v${pkgver}/LICENSES/CC0-1.0.txt"
	"LICENSE-ISC-${pkgver}.txt::https://raw.githubusercontent.com/beyond-all-reason/bar-lobby/v${pkgver}/LICENSES/ISC.txt"
	"LicenseRef-IFOPE-${pkgver}.txt::https://raw.githubusercontent.com/beyond-all-reason/bar-lobby/v${pkgver}/LICENSES/LicenseRef-IFOPE.txt"
	"LicenseRef-UNKNOWN-${pkgver}.txt::https://raw.githubusercontent.com/beyond-all-reason/bar-lobby/v${pkgver}/LICENSES/LicenseRef-UNKNOWN.txt"
	"LICENSE-MIT-${pkgver}.txt::https://raw.githubusercontent.com/beyond-all-reason/bar-lobby/v${pkgver}/LICENSES/MIT.txt"
	"LICENSE-OFL-1.1-${pkgver}.txt::https://raw.githubusercontent.com/beyond-all-reason/bar-lobby/v${pkgver}/LICENSES/OFL-1.1.txt"
	"Unlicense-${pkgver}.txt::https://raw.githubusercontent.com/beyond-all-reason/bar-lobby/v${pkgver}/LICENSES/Unlicense.txt"
	"${pkgname%-bin}.js"
	"${pkgname%-bin}.sh"
)
sha256sums=('b864ccc57d4192ab3dd116355e288ec22d17ceb3ea820b2289dcd69f1fa4a6ce'
            'aacbf85b939d752b122a6d2eb50650796b7ccf4d38d72bd9ef8b5c47022cdbe8'
            '4f3c4a321eb0c73182eee7afa3fe0111e24dec193f2d6febcf4207f26af26839'
            'ea55e798a1b601516093201441b474c7499b37db0e8920d7b96a21c2d67465b6'
            'a2010f343487d3f7618affe54f789f5487602331c0a8d03f49e9a7c547cf0499'
            'f2ec607f67bb0dd3053b49835b02110d5cd0f8eb6da3aac4dc0b142a6b299be9'
            '259e4782bab664d1842d36f2bd642748357a53187617664bb01dcda9ee500b91'
            '5c9198cbb9b1a1579acdf3742284e65db9ab5abcff83b802d5da6923d0f4c3d5'
            'b05785f9f18e6716bab63424b11454513b9943a222595b70411009202fc592b5'
            '8eea8287e5876b539670cadb82e99f9a7afddec6f6730811be1daf25d2e9bcfd'
            '0bdebfeda07d45dada625ae1317c6f833186e798b171d0db640bcf32e92a8240'
            'a110ef36cd7a1bedb46b8d137f3a5e273d11c78cc1d24ce78983319ae70fa218'
            '739eaf5396ac7f1373d907904f068e8a10a18ef91af7c35ca05adbff46322c97')
_get_app_dir() {
	find "${srcdir}" -type f -name resources.pak ! -path '*/node_modules/*' \
		-exec sh -c '[ -d "${1%/*}/resources" ] && printf "%s\n" "${1%/*}"' _ {} \; -quit 2>/dev/null
}
_check_electron_version() {
	_ev=$(strings "$(find "${_app_dir}" -maxdepth 1 -type f -executable -printf '%s %p\n' | sort -nr | head -1 | cut -d' ' -f2-)" | grep -oP 'Electron/\K[0-9]+' | head -1)
	[[ -z "$_ev" ]] && {
		echo -e "\033[1;31mNON-ELECTRON SOFTWARE DETECTED\033[0m"
		return
	}
	[[ "$_ev" != "$_electronversion" ]] && {
		echo -e "Electron version mismatch: \033[1;31m${_ev}\033[0m (declared \033[1;32m${_electronversion}\033[0m); update _electronversion and regenerate .SRCINFO"
		error "aborting"
		exit 1
	}
	echo -e "Electron version: \033[1;32m${_ev}\033[0m"
}
_delete_other_arch_files() {
	_arch_regex='darwin|macos|osx|android|bsd|musl|loong|riscv|win32|win64|ia32'
	_target_dir="${_app_dir}/resources"
	[[ ${CARCH:-} == aarch64 ]] && _arch_regex+='|x64|amd64|x86_64' || _arch_regex+='|arm64|aarch64|armv[67]l?'
	_regex_full=".*/([^/]*[^[:alnum:]])?(${_arch_regex})([^[:alnum:]].*)?$"
	find "${_target_dir}" -mindepth 1 -regextype posix-extended \
		\( -ipath '*/assets/*' -o -ipath '*/icons/*' -o -ipath '*/locales/*' -o -ipath '*.appiconset*' -o -ipath '*.iconset*' \) -prune -o \
		\( \( -type d -o \( -type f \( -name '*.node' -o -name '*.so*' -o -name '*.dll' -o -name '*.dylib' -o -name '*.exe' -o -name '*.lib' \) \) \) -iregex "${_regex_full}" \
		-o \( -type f -iregex '.*/(app-update\.yml|default_app\.asar|package-type|apparmor-profile)$' \) \) -prune -exec rm -rf -- {} +
}
_install_icons() {
	_search_dir="${1:-$srcdir}"
	_app_name="${pkgname%-bin}"
	while IFS= read -r -d '' _icon; do
		_icon_ext=${_icon##*.}
		_icon_size=scalable
		[[ $_icon_ext == png ]] && {
			_icon_size=$(od -An -tu4 --endian=big -j16 -N8 "$_icon" | awk '{print $1"x"$2}')
			[[ $_icon_size =~ ^[0-9]+x[0-9]+$ ]] || _icon_size=scalable
		}
		install -Dm644 "$_icon" "${pkgdir}/usr/share/icons/hicolor/${_icon_size}/apps/${_app_name}.${_icon_ext}"
	done < <(find "$_search_dir" \( -path '*icons/hicolor/*' -o -path '*/share/pixmaps/*' \) \
		-type f \( -name '*.png' -o -name '*.svg' \) -print0 2>/dev/null)
}
prepare() {
	sed -i -e "
        s/@electronversion@/${_electronversion}/g
        s/@appname@/${pkgname%-bin}/g
    " "${srcdir}/${pkgname%-bin}.sh" "${srcdir}/${pkgname%-bin}.js"
	chmod +x "${srcdir}/${pkgname%-bin}-${pkgver}-${CARCH}.AppImage"
	rm -rf "${srcdir}/squashfs-root"
	"${srcdir}/${pkgname%-bin}-${pkgver}-${CARCH}.AppImage" --appimage-extract >/dev/null
	_app_dir="$(_get_app_dir)"
	_check_electron_version
	sed -i "s/AppRun --no-sandbox/${pkgname%-bin}/g" "${_app_dir}/${pkgname%-bin}.desktop"
	_delete_other_arch_files
	find "${_app_dir}/resources" -type d -perm 700 -exec chmod 755 {} +
	ln -sf "/usr/bin/7za" "${_app_dir}/resources/app.asar.unpacked/node_modules/7zip-bin/linux/x64/7za"
}
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm644 "${srcdir}/${pkgname%-bin}.js" -t "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "${_app_dir}/resources/." "${pkgdir}/usr/lib/${pkgname%-bin}/"
	install -Dm644 "${_app_dir}/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
	_install_icons
	install -Dm644 "${srcdir}/LICENSE-CC-BY-3.0-${pkgver}.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-CC-BY-3.0.txt"
	install -Dm644 "${srcdir}/LICENSE-CC-BY-NC-ND-4.0-${pkgver}.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-CC-BY-NC-ND-4.0.txt"
	install -Dm644 "${srcdir}/LICENSE-CC-BY-SA-3.0-${pkgver}.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-CC-BY-SA-3.0.txt"
	install -Dm644 "${srcdir}/LICENSE-CC0-1.0-${pkgver}.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-CC0-1.0.txt"
	install -Dm644 "${srcdir}/LICENSE-ISC-${pkgver}.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-ISC.txt"
	install -Dm644 "${srcdir}/LicenseRef-IFOPE-${pkgver}.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LicenseRef-IFOPE.txt"
	install -Dm644 "${srcdir}/LicenseRef-UNKNOWN-${pkgver}.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LicenseRef-UNKNOWN.txt"
	install -Dm644 "${srcdir}/LICENSE-MIT-${pkgver}.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT.txt"
	install -Dm644 "${srcdir}/LICENSE-OFL-1.1-${pkgver}.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-OFL-1.1.txt"
	install -Dm644 "${srcdir}/Unlicense-${pkgver}.txt" "${pkgdir}/usr/share/licenses/${pkgname}/Unlicense.txt"
}