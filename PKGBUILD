# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=netcatty
_pkgname=Netcatty
pkgver=2.0.0
pkgrel=1
pkgdesc="AI-Powered SSH Client, SFTP Browser & Terminal Manager."
arch=(
	'aarch64'
	'x86_64'
)
url="https://netcatty.app/"
_ghurl="https://github.com/binaricat/Netcatty"
license=('GPL-3.0-only')
depends=(
	'alsa-lib'
	'dbus'
	'ffmpeg'
	'fontconfig'
	'libx11'
	'libxcb'
	'libxkbcommon-x11'
	'libxi'
	'libxrender'
	'systemd-libs'
	'vulkan-icd-loader'
	'wayland'
	'xdg-utils'
)
makedepends=(
	'rustup'
	'gendesk'
	'python'
	'nodejs'
	'cmake'
	'clang'
	'pkgconf'
	'nasm'
	'openssl'
	'alsa-lib'
	'libxkbcommon-x11'
	'libxcb'
	'libx11'
	'libxi'
	'libxrender'
	'wayland'
	'fontconfig'
	'dbus'
	'systemd-libs'
	'vulkan-icd-loader'
	'gtk3'
	'imagemagick'
	'perl'
)
options=(
	'!strip'
	'!lto'
	'!emptydirs'
	'!debug'
)
source=("${pkgname}-${pkgver}.tar.gz::${_ghurl}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('f011191367eab25f8b030ac823058c85082972c284c6343d0e308f047a02884c')
_get_project_dir() {
	printf '%s\n' "${srcdir}/${_pkgname}-${pkgver}"
}
_get_app_dir() {
	printf '%s\n' "$(_get_project_dir)/target/release"
}
_set_build_cache() {
	export HOME="${srcdir}/.home"
	export XDG_CACHE_HOME="${HOME}/.cache"
	export XDG_CONFIG_HOME="${HOME}/.config"
	export XDG_DATA_HOME="${HOME}/.local/share"
	export XDG_STATE_HOME="${HOME}/.local/state"
	mkdir -p "${HOME}" "${XDG_CACHE_HOME}" "${XDG_CONFIG_HOME}" "${XDG_DATA_HOME}" "${XDG_STATE_HOME}"
}
_set_rust_build_env() {
	_set_build_cache
	export RUSTUP_HOME="${HOME}/.rustup"
	export CARGO_HOME="${HOME}/.cargo"
	export CARGO_NET_RETRY=6
	export CARGO_HTTP_MULTIPLEXING=false
	export CARGO_INCREMENTAL=0
	export CARGO_TERM_COLOR=never
	export CARGO_BUILD_JOBS=3
	export CARGO_PROFILE_RELEASE_LTO=off
	export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
	export AWS_LC_SYS_USE_SYSTEM=0
	mkdir -p "${RUSTUP_HOME}" "${CARGO_HOME}"
}
_generate_icons() {
	_src="$(_get_project_dir)/build/icons/512x512.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%[fx:min(w,h)]' "$_src") || return 1
	for _size in 16 24 32 48 64 96 128 256 512 1024; do
		(( _size <= _max )) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "$_src" -background none -filter Lanczos -resize "${_size}x${_size}^" \
			-gravity center -extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 "${_dir}/${_size}x${_size}/apps/${pkgname}.png"
	done
}
prepare() {
	cd "$(_get_project_dir)"
	_set_rust_build_env
	rustup update stable
	rustup default stable
	gendesk -q -f -n \
		--pkgname="${pkgname}" \
		--pkgdesc="${pkgdesc}" \
		--categories="Network;TerminalEmulator;" \
		--mimetypes="x-scheme-handler/ssh;x-scheme-handler/telnet;x-scheme-handler/jms;" \
		--name="${_pkgname}" \
		--exec="${pkgname} %U"
	node scripts/prepare-roaming-clients.cjs
}
build() {
	cd "$(_get_project_dir)"
	_set_rust_build_env
	cargo build --locked --release -p "${pkgname}-gpui" --bin "${pkgname}-gpui"
	env -i PATH='' "./target/release/${pkgname}-gpui" --check-bundled-assets
}
package() {
	_app_dir="$(_get_app_dir)"
	local _linux_target=$([[ "${CARCH}" == "aarch64" ]] && echo linux-arm64 || echo linux-x64)
	install -Dm755 "${_app_dir}/${pkgname}-gpui" "${pkgdir}/usr/lib/${pkgname}/${pkgname}"
	install -Dm755 "$(_get_project_dir)/resources/mosh/${_linux_target}/mosh-client" -t "${pkgdir}/usr/lib/${pkgname}/resources/mosh/${_linux_target}"
	install -Dm755 "$(_get_project_dir)/resources/et/${_linux_target}/et" -t "${pkgdir}/usr/lib/${pkgname}/resources/et/${_linux_target}/et"
	install -Dm644 "$(_get_project_dir)/app/assets/fonts/JetBrainsMono-OFL.txt" "${pkgdir}/usr/lib/${pkgname}/resources/licenses/JetBrainsMono/OFL.txt"
	install -Dm755 -d "${pkgdir}/usr/bin"
	ln -s "/usr/lib/${pkgname}/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/${pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "$(_get_project_dir)/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}