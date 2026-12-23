# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=atrust-bin
_pkgname=aTrust
_vendor=sangfor
_debname="cn.com.${_vendor}.${pkgname%-bin}"
pkgver=2.5.16.41
_electronversion=9
pkgrel=3
pkgdesc="Sangfor ssl sdp client."
arch=('x86_64')
url="https://www.sangfor.com/"
license=('LicenseRef-unknown')
conflicts=("${pkgname%-bin}")
provides=("${pkgname%-bin}=${pkgver}")
depends=(
	'libxss'
	'qt5-base'
	'java-runtime'
	'gtk3'
	'libxrandr'
	'cairo'
	'libxcomposite'
	'at-spi2-core'
	'alsa-lib'
	'libxtst'
	'nodejs'
)
options=(
	'!strip'
	'!emptydirs'
)
makedepends=('patchelf')
source=(
	"${pkgname%-bin}-${pkgver}.deb::https://atrustcdn.sangfor.com/standard/linux/${pkgver}/uos/amd64/${_pkgname}Installer_amd64.deb"
	"bsod_checker.js"
	"${pkgname%-bin}.sh"
)
sha256sums=('360c78dd8be33fc9030a039ad3bf735d0812132071c05b280115642d4be146f5'
            'ac3ce1d29ee40bec9b5c1814a1972cd81373b1c2cce4cf3d3c66a0544186bd5d'
            'bfdb94bebbda8a7c1251632751bda8efabe6c882a2fbb77bc8e0a2375ea9d249')
_get_app_dir() {
	find "${srcdir}" -type f -name resources.pak ! -path '*/node_modules/*' \
		-exec sh -c '[ -d "${1%/*}/resources" ] && printf "%s\n" "${1%/*}"' _ {} \; -quit 2>/dev/null
}
_check_electron_version() {
	_electronbin=$(find "${_app_dir}" -maxdepth 1 -type f -executable -printf '%s %p\n' | sort -nr | head -1 | cut -d' ' -f2-)
	[[ -n "$_electronbin" ]] && _ev=$(strings "$_electronbin" | grep -oP 'Electron/\K[0-9]+' | head -1) || _ev=
	[[ -z "$_ev" ]] && { echo -e "\033[1;31mNON-ELECTRON SOFTWARE DETECTED\033[0m"; return; }
	[[ "$_ev" != "$_electronversion" ]] && { echo -e "Electron version mismatch: \033[1;31m${_ev}\033[0m (declared \033[1;32m${_electronversion}\033[0m); update _electronversion and regenerate .SRCINFO"; error "aborting"; exit 1; }
	echo -e "Electron version: \033[1;32m${_ev}\033[0m"
}
makedepends+=('imagemagick')
_generate_icons() {
	_src="${srcdir}/usr/share/pixmaps/${_pkgname}.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%w' "${_src}[0]") || return 1
	[[ "${_src}" == *.svg ]] && install -Dm644 "${_src}" "${_dir}/scalable/apps/${pkgname%-bin}.svg"
	for _size in 16 22 24 32 48 64 96 128 192 256 512 1024; do
		(( _size <= _max )) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "${_src}[0]" -background none -filter Lanczos -resize "${_size}x${_size}^" \
			-gravity center -extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 "${_dir}/${_size}x${_size}/apps/${pkgname%-bin}.png"
	done
}
prepare() {
	sed -i \
		-e "s/@appname@/${_vendor}/g" \
		-e "s/@runpath@/${_pkgname}/g" \
		-e "s/@runname@/${_pkgname}Tray/g" \
		"${srcdir}/${pkgname%-bin}.sh"
	bsdtar -xf "${srcdir}/data."*
	_app_dir="$(_get_app_dir)"
	_check_electron_version
	sed -i \
		-e "s|/usr/share/${_vendor}/${_pkgname}/${_pkgname}Tray|${pkgname%-bin}|g" \
		-e 's/ --no-sandbox --disable-gpu//g' \
		-e "s/Icon=${_pkgname}/Icon=${pkgname%-bin}/g" \
		-e "s/GenericName=sdp client/GenericName=${_pkgname}/g" \
		-e '/packagename/d' \
		"${srcdir}/usr/share/applications/${_debname}.desktop"
	rm -rf \
		"${_app_dir}/resources/lib/"{libstdc++.so.6,libqxcb.so,libxcb.so.1,libxcb-xinerama.so.0} \
		"${_app_dir}/uem/lib/libstdc++.so.6"
	patchelf --clear-execstack "${_app_dir}/resources/bin/libmmkv.so"
	install -Dm644 "${srcdir}/bsod_checker.js" -t "${_app_dir}/resources/app/src/service"
}
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/share"
	cp -a "${srcdir}/usr/share/${_vendor}" "${pkgdir}/usr/share"
	install -Dm644 "${srcdir}/usr/lib/systemd/system/"* -t "${pkgdir}/usr/lib/systemd/system"
	install -Dm644 "${srcdir}/usr/lib/systemd/user/"* -t "${pkgdir}/usr/lib/systemd/user"
	_generate_icons
	install -Dm644 "${srcdir}/usr/share/applications/${_debname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	install -Dm644 "${_app_dir}/LICENSE"* -t "${pkgdir}/usr/share/licenses/${pkgname}"
	install -Dm644 /dev/stdin "${pkgdir}/usr/lib/tmpfiles.d/${pkgname}.conf" <<-EOF
		d /usr/share/${_vendor}/.${_pkgname} 0777 root root -
		d /usr/share/${_vendor}/.${_pkgname}/bin 0777 root root -
		d /usr/share/${_vendor}/.${_pkgname}/tmp 0777 root root -
		d /usr/share/${_vendor}/.${_pkgname}/Crash 0777 root root -
		d /usr/share/${_vendor}/.${_pkgname}/database 0777 root root -
		d /usr/share/${_vendor}/.${_pkgname}/iddbase 0777 root root -
		d /usr/share/${_vendor}/.${_pkgname}/var 0777 root root -
		d /usr/share/${_vendor}/.${_pkgname}/var/run 0777 root root -
		d /usr/share/${_vendor}/.${_pkgname}/var/conf 0777 root root -
		d /usr/share/${_vendor}/.${_pkgname}/var/database 0777 root root -
		d /usr/share/${_vendor}/.${_pkgname}/var/run/plugin-daemon 0777 root root -
		d /usr/share/${_vendor}/.${_pkgname}/var/run/plugins/${_pkgname}Core 0777 root root -
		d /usr/share/${_vendor}/.${_pkgname}/var/run/plugins/${_pkgname}Tunnel 0777 root root -
	EOF
	install -Dm644 /dev/stdin "${pkgdir}/usr/lib/systemd/system/${_pkgname}Daemon.service.d/10-arch.conf" <<-'EOF'
		[Service]
		Environment="LD_PRELOAD=/usr/share/sangfor/aTrust/resources/bin/libcurl.so"
		KillMode=control-group
		TimeoutStopSec=30s
	EOF
}