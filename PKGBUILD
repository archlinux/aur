# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
#获取版本号及下载地址：
#https://comate-ide.bj.bcebos.com/updates/stable/linux/arm64/latest.json
#https://comate-ide.bj.bcebos.com/updates/stable/linux/x64/latest.json
pkgname=comate-bin
_pkgname=Comate
pkgver=3.11.6
_version=fde8029f23c9ecde88e649cb9a1e7681ebdf28ef-280960170
pkgrel=1
pkgdesc="Code as you like, one step ahead, and understand your intelligent code assistant better."
arch=(
	'aarch64'
	'x86_64'
)
url="https://comate.baidu.com"
license=('LicenseRef-custom')
conflicts=("${pkgname%-bin}")
provides=("${pkgname%-bin}=${pkgver}")
depends=(
	'nodejs'
	'python'
	'python-fonttools'
	'perl'
	'libxkbfile'
	'libsecret'
	'webkit2gtk-4.1'
	'python-yaml'
	'python-lxml'
)
optdepends=(
	'bash'
	'zsh'
)
options=(
	'!emptydirs'
	'!strip'
)
source=(
	"LICENSE-${pkgver}::https://cloud.baidu.com/doc/COMATE/s/glxiygwdx"
	"${pkgname%-bin}.js"
	"${pkgname%-bin}.desktop"
	"${pkgname%-bin}-url-handler.desktop"
	"${pkgname%-bin}.js"
	"${pkgname%-bin}.sh"
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.tar.gz::https://comate-ide.cdn.bcebos.com/download/stable/${_version}/${_pkgname}-linux-arm64.tar.gz")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.tar.gz::https://comate-ide.cdn.bcebos.com/download/stable/${_version}/${_pkgname}-linux-x64.tar.gz")
sha256sums=('9e8b79a1baff0de6feff48d50a334fe5377ab448a4422b5789c64a99ecca6a80'
            'a110ef36cd7a1bedb46b8d137f3a5e273d11c78cc1d24ce78983319ae70fa218'
            '0c8fee636da036e57fcde0385bdc698126c4b179de663ad315e8299d483abc9d'
            '787bf0078b80c66fa5b8191991700afd6e32e9f285cdb32f69791b8894c86fd5'
            'a110ef36cd7a1bedb46b8d137f3a5e273d11c78cc1d24ce78983319ae70fa218'
            '739eaf5396ac7f1373d907904f068e8a10a18ef91af7c35ca05adbff46322c97')
sha256sums_aarch64=('8c0a448b6645c7c12cef6c51943345ab8e34990dc47dabd546950e7af4df76be')
sha256sums_x86_64=('73f197bca5c979419d27f639c072e0a1cea7c87a10348adcdb9305161317a0ff')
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
makedepends+=('imagemagick')
_generate_icons() {
	local _src="$(_get_app_dir)/resources/app/resources/linux/code.png" _max _size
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
	sed -i -e "
		s/@ELECTRON@/electron${_electronversion}/g
		s/@name@/${pkgname%-bin}/g
	" "${srcdir}/${pkgname%-bin}.js"
	_delete_other_arch_files
	rm -rf "$(_get_app_dir)/resources/app/extensions/preview-dev-tools"
}
package() {
	_check_electron_version
	depends+=("electron${_electronversion}")
	sed -i -e "
		s/@electronversion@/${_electronversion}/g
		s/@appname@/${pkgname%-bin}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm755 "${srcdir}/${pkgname%-bin}.js" -t "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "$(_get_app_dir)/resources/app" "${pkgdir}/usr/lib/${pkgname%-bin}/"
	_generate_icons
	install -Dm644 "${srcdir}/${pkgname%-bin}"*.desktop -t "${pkgdir}/usr/share/applications"
	[ -x "/usr/bin/bash" ] && install -Dm644 "$(_get_app_dir)/resources/completions/bash/${pkgname%-bin}" -t "${pkgdir}/usr/share/bash-completion/completions"
	[ -x "/usr/bin/zsh" ] && install -Dm644 "$(_get_app_dir)/resources/completions/zsh/_${pkgname%-bin}" -t "${pkgdir}/usr/share/zsh/site-functions"
	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}