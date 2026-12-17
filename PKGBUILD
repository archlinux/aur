# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=rayburst-git
_pkgname=Rayburst
pkgver=4.1.4.r0.g182f38f
_nodeversion=24
pkgrel=1
pkgdesc="Redefining the open-source download manager."
arch=(
	'aarch64'
	'x86_64'
)
url="https://rayburst.pages.dev/"
_ghurl="https://github.com/AnInsomniacy/rayburst"
license=('MIT')
provides=("${pkgname%-git}=${pkgver%.r*}")
conflicts=("${pkgname%-git}")
depends=(
	'gtk3'
	'gdk-pixbuf2'
	'webkit2gtk-4.1'
	'libayatana-appindicator'
)
makedepends=(
	'nvm'
	'git'
	'rustup'
	'pnpm'
	'jq'
)
source=("${pkgname%-git}.git::git+${_ghurl}.git")
sha256sums=('SKIP')
_get_project_dir() {
	printf '%s\n' "${srcdir}/${pkgname%-git}.git"
}
pkgver() {
	cd "$(_get_project_dir)" || return 1
	_pkver_tag=$(git describe --tags --abbrev=0 2>/dev/null || :)
	_pkver_count=$(git rev-list --count "${_pkver_tag:+${_pkver_tag}..}HEAD");_pkver_short=$(git rev-parse --short=7 HEAD)
	_pkver_version=${_pkver_tag#[vV]}; _pkver_version=${_pkver_version//-/_}
	[[ -n ${_pkver_tag} ]] && printf '%s.r%s.g%s\n' "${_pkver_version}" "${_pkver_count}" "${_pkver_short}" || printf 'r%s.%s\n' "${_pkver_count}" "${_pkver_short}"
}
_ensure_local_nvm() {
	local NVM_DIR="${srcdir}/.nvm"
	source /usr/share/nvm/init-nvm.sh || [[ $? != 1 ]]
	nvm install "${_nodeversion}"
	nvm use "${_nodeversion}"
}
_get_app_dir() {
	printf '%s\n' "$(_get_project_dir)/src-tauri/release/target"
}
_set_build_cache() {
	export HOME="${srcdir}/.home"
	export XDG_CACHE_HOME="${HOME}/.cache"
	export XDG_CONFIG_HOME="${HOME}/.config"
	export XDG_DATA_HOME="${HOME}/.local/share"
	export XDG_STATE_HOME="${HOME}/.local/state"
	mkdir -p "${HOME}" "${XDG_CACHE_HOME}" "${XDG_CONFIG_HOME}" "${XDG_DATA_HOME}" "${XDG_STATE_HOME}"
}
_set_pnpm_build_env() {
	_set_build_cache
	export PNPM_HOME="${HOME}/.pnpm/bin" pnpm_config_cache_dir="${HOME}/.pnpm_cache" \
		pnpm_config_store_dir="${HOME}/.pnpm_store" pnpm_config_global_dir="${HOME}/.pnpm/global" \
		pnpm_config_state_dir="${HOME}/.pnpm/state" pnpm_config_node_linker=hoisted \
		pnpm_config_minimum_release_age=0 pnpm_config_update_notifier=false \
		pnpm_config_block_exotic_subdeps=false pnpm_config_strict_dep_builds=false \
		COREPACK_HOME="${HOME}/.corepack" npm_config_cache="${HOME}/.npm_cache"
	export COREPACK_NPM_REGISTRY="${COREPACK_NPM_REGISTRY:-${NPM_CONFIG_REGISTRY:-https://registry.npmjs.org}}"
	export npm_config_registry="${COREPACK_NPM_REGISTRY}"
	mkdir -p "${PNPM_HOME}" "${pnpm_config_cache_dir}" "${pnpm_config_store_dir}" \
		"${pnpm_config_global_dir}" "${pnpm_config_state_dir}" "${COREPACK_HOME}" "${npm_config_cache}"
	export PATH="${PNPM_HOME}:${PATH}"
	local _pkgjson="$(_get_project_dir)/package.json" _ver
	_ver="${_pnpmver:-$(grep -o '"packageManager"[^,]*' "${_pkgjson}" 2>/dev/null | grep -oE 'pnpm@[^"+]+' | head -n1 | sed 's/^pnpm@//')}"
	[ -n "${_ver}" ] || _ver="$(grep -oE '"pnpm"[[:space:]]*:[[:space:]]*"[^"]+"' "${_pkgjson}" 2>/dev/null | grep -oE '[0-9][0-9.]*' | head -n1)"
	[ -n "${_ver}" ] && npm install -g "pnpm@${_ver}" --prefix "${HOME}/.pnpm" --registry "${COREPACK_NPM_REGISTRY}" || :
}
_set_rust_build_env() {
	_set_build_cache
	export RUSTUP_HOME="${HOME}/.rustup"
	export CARGO_HOME="${HOME}/.cargo"
	export CARGO_NET_GIT_FETCH_WITH_CLI=true
	export CARGO_NET_RETRY=5
	export CARGO_HTTP_MULTIPLEXING=false
	export CARGO_INCREMENTAL=0
	export CARGO_TERM_COLOR=never
	export CARGO_PROFILE_RELEASE_STRIP=symbols
	mkdir -p "${RUSTUP_HOME}" "${CARGO_HOME}"
}
makedepends+=('imagemagick')
_generate_icons() {
	_src="$(_get_project_dir)/src-tauri/icons/128x128@2x.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%[fx:min(w,h)]' "$_src") || return 1
	for _size in 16 24 32 48 64 96 128 256 512 1024; do
		(( _size <= _max )) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "$_src" -background none -filter Lanczos -resize "${_size}x${_size}^" \
			-gravity center -extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 "${_dir}/${_size}x${_size}/apps/${pkgname%-git}.png"
	done
}
prepare() {
	cd "$(_get_project_dir)"
	_ensure_local_nvm
	_set_pnpm_build_env
	_set_rust_build_env
	jq '.bundle.active = false' src-tauri/tauri.conf.json > tmp.json && mv tmp.json src-tauri/tauri.conf.json
	sed -i -e "
		s/{{categories}}/Network;/g
		s/{{comment}}/${pkgdesc}/g
		s/{{exec}}/${pkgname%-git}/g
		s/{{icon}}/${pkgname%-git}/g
		s/{{name}}/${_pkgname}/g
	" "src-tauri/linux/${pkgname%-git}.desktop.hbs"
	rustup update stable
	rustup default stable
	export NODE_ENV=development
	pnpm install
}
build() {
	cd "$(_get_project_dir)"
	_ensure_local_nvm
	_set_pnpm_build_env
	_set_rust_build_env
	export NODE_ENV=production
	pnpm run tauri build
}
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${_app_dir}/"{aria2-next,"${pkgname%-git}","${pkgname%-git}-browser-launcher"} -t "${pkgdir}/usr/lib/${_pkgname}/bin"
	install -dm755 "${pkgdir}/usr/bin"
	ln -s "/usr/lib/${_pkgname}/bin/${pkgname%-git}" "${pkgdir}/usr/bin/${pkgname%-git}"
	cp -a "${_app_dir}/data" "${pkgdir}/usr/lib/${_pkgname}"
	install -Dm644 "$(_get_project_dir)/src-tauri/linux/${pkgname%-git}.desktop.hbs" "${pkgdir}/usr/share/applications/${pkgname%-git}.desktop"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}