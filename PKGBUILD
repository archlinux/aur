# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=mqttx-git
_pkgname=MQTTX
pkgver=1.14.1.r0.g2dd631d
_electronversion=39
_nodeversion=22
pkgrel=1
pkgdesc="An open-source, cross-platform MQTT 5.0 client toolbox from EMQ for developing, testing, and troubleshooting IoT applications."
arch=(
	'aarch64'
	'x86_64'
)
url="https://mqttx.app/"
_ghurl="https://github.com/emqx/MQTTX"
license=('Apache-2.0')
depends=(
	"electron${_electronversion}"
)
makedepends=(
	'npm'
	'git'
	'nvm'
	'gendesk'
	'yarn'
	'python'
	'jq'
)
source=(
	"${pkgname//-/.}::git+${_ghurl}.git"
	"${pkgname%-git}.js"
	"${pkgname%-git}.sh"
)
sha256sums=('SKIP'
            '6f8669417f05944feb8fec340e66e6bef82c13fd85c24fbeb8edb937379bce18'
            '4a62f997517b2b81c28749c9a7d54442d66fb11de1aebe80af0880851d9b012f')
_get_project_dir() {
	printf '%s\n' "${srcdir}/${pkgname%-git}.git"
}
pkgver() {
	cd "$(_get_project_dir)" || return 1
	set -o pipefail
	git describe --long --tags --abbrev=7 2>/dev/null |
		sed 's/^[vV]\([0-9]\)/\1/;s/\([^-]*-g\)/r\1/;s/-/./g' ||
		printf 'r%s.%s\n' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}
_ensure_local_nvm() {
	local NVM_DIR="${srcdir}/.nvm"
	source /usr/share/nvm/init-nvm.sh || [[ $? != 1 ]]
	nvm install "${_nodeversion}"
	nvm use "${_nodeversion}"
}
_get_app_dir() {
	find "${srcdir}" -type f -name "resources.pak" ! -path "*/node_modules/*" -printf '%h\n' 2>/dev/null \
		| while read -r d; do [[ -d "${d}/resources" ]] && { echo "$d"; return 0; }; done
}
_get_electron_version() {
	_electronversion=$(jq -r '.. | (.electron? // empty) | strings' "$(_get_project_dir)/package.json" 2>/dev/null | sed 's/^[^0-9]*//' | grep -E '^[0-9]' | head -1 | sed 's/\..*//')
	[[ "$_electronversion" =~ ^[0-9] ]] || return 1 ; echo -e "Electron version: \033[1;32m${_electronversion}\033[0m"
}
_delete_other_arch_files() {
	_arch_regex='darwin|macos|osx|android|bsd|musl|loong|riscv|win32|win64|ia32'; _target_dir="${_app_dir}/resources"
	[[ ${CARCH:-} == aarch64 ]] && _arch_regex+='|x64|amd64|x86_64' || _arch_regex+='|arm64|aarch64|armv[67]l?'
	_regex_full=".*/([^/]*[^[:alnum:]])?(${_arch_regex})([^[:alnum:]].*)?$"
	find "${_target_dir}" -mindepth 1 -regextype posix-extended \
		\( -ipath '*/assets/*' -o -ipath '*/icons/*' -o -ipath '*/locales/*' -o -ipath '*.appiconset*' -o -ipath '*.iconset*' \) -prune -o \
		\( \( -type d -o \( -type f \( -name '*.node' -o -name '*.so*' -o -name '*.dll' -o -name '*.dylib' -o -name '*.exe' -o -name '*.lib' \) \) \) -iregex "${_regex_full}" \
		-o \( -type f -iregex '.*/(app-update\.yml|default_app\.asar|package-type|apparmor-profile)$' -o -type f \( -iname '*.exe' -o -iname '*.dll' \) \) \) -prune -exec rm -rf -- {} +
}
_set_electron_build_env() {
	export ELECTRON_DIST="/usr/lib/electron${_electronversion}"
	export ELECTRON_OVERRIDE_DIST_PATH="${ELECTRON_DIST}"
	export ELECTRON_SKIP_BINARY_DOWNLOAD=1
	export ELECTRON_BUILDER_OFFLINE=true
	export SYSTEM_ELECTRON_VERSION="$(env -u ELECTRON_RUN_AS_NODE electron${_electronversion} -v | sed 's/^v//')"
}
_set_build_cache() {
	export HOME="${srcdir}/.home"
	export XDG_CACHE_HOME="${HOME}/.cache"
	export XDG_CONFIG_HOME="${HOME}/.config"
	export XDG_DATA_HOME="${HOME}/.local/share"
	export XDG_STATE_HOME="${HOME}/.local/state"
	mkdir -p "${HOME}" "${XDG_CACHE_HOME}" "${XDG_CONFIG_HOME}" "${XDG_DATA_HOME}" "${XDG_STATE_HOME}"
}
_set_yarn_build_env() {
	_set_build_cache
	local _p="$(_get_project_dir)" _r="${NPM_CONFIG_REGISTRY:-https://registry.yarnpkg.com}"
	export YARN_CACHE_FOLDER="${HOME}/.yarn/cache" COREPACK_HOME="${HOME}/.corepack" npm_config_cache="${HOME}/.npm_cache" \
		COREPACK_NPM_REGISTRY="${_r}" npm_config_registry="${_r}" YARN_NETWORK_CONCURRENCY=32
	if [[ -f "${_p}/.yarnrc.yml" ]]; then
		local _v; _v="$(jq -r '.packageManager // "" | sub("^yarn@";"") | split("[+ ]")[0]' "${_p}/package.json" 2>/dev/null)"
		export YARN_GLOBAL_FOLDER="${HOME}/.yarn/berry" YARN_NODE_LINKER=node-modules YARN_NM_MODE=hardlinks-local \
			YARN_ENABLE_GLOBAL_CACHE=false YARN_ENABLE_MIRROR=false YARN_ENABLE_SCRIPTS=true YARN_ENABLE_TELEMETRY=false \
			YARN_HTTP_TIMEOUT=600000 YARN_HTTP_RETRY=5 YARN_NPM_REGISTRY_SERVER="${_r}"
		[[ -n "${_v}" ]] && npm install -g "@yarnpkg/cli-dist@${_v}" --prefix "${HOME}/.yarn/install" --registry "${_r}" && export PATH="${HOME}/.yarn/install/bin:${PATH}"
	else
		export YARN_GLOBAL_FOLDER="${HOME}/.yarn/global" YARN_LINK_FOLDER="${HOME}/.yarn/link" YARN_TEMP_FOLDER="${HOME}/.yarn/tmp" \
			YARN_NETWORK_TIMEOUT=600000 YARN_CHILD_CONCURRENCY="$(nproc)" YARN_FROZEN_LOCKFILE=false YARN_IGNORE_ENGINES=true \
			YARN_PRODUCTION=false YARN_REGISTRY="${_r}"
	fi
	mkdir -p "${YARN_CACHE_FOLDER}" "${COREPACK_HOME}" "${npm_config_cache}" "${YARN_GLOBAL_FOLDER}"
	[[ -f "${_p}/yarn.lock" ]] && grep -q 'registry.yarnpkg.com' "${_p}/yarn.lock" && sed -i "s|https://registry.yarnpkg.com/|${_r%/}/|g" "${_p}/yarn.lock" || :
}
makedepends+=('imagemagick')
_generate_icons() {
	_src="$(_get_project_dir)/public/icons/app.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%[fx:min(w,h)]' "$_src") || return 1
	[[ "${_src}" == *.svg ]] && install -Dm644 "${_src}" "${_dir}/scalable/apps/${pkgname%-bin}.svg"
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
	_get_electron_version
	sed -i -e "
		s/@electronversion@/${_electronversion}/g
		s/@appname@/${pkgname%-git}/g
	" "${srcdir}/${pkgname%-git}.sh"
	gendesk -f -n -q \
		--pkgname="${pkgname%-git}" \
		--pkgdesc="${pkgdesc}" \
		--categories="Development" \
		--name="${_pkgname}" \
		--exec="${pkgname%-git} %U"
	_ensure_local_nvm
	_set_electron_build_env
	_set_yarn_build_env
	jq --arg ver "${SYSTEM_ELECTRON_VERSION}" '.devDependencies.electron = $ver' package.json > package.json.tmp && mv package.json.tmp package.json
	local _buildarch=$([[ "${CARCH}" == "aarch64" ]] && echo arm64 || echo x64)
	sed -i -e "
		/snap/d
		/rpm/d
		/deb/d
		s/AppImage/dir/g
		s/'x64', 'arm64'/'${_buildarch}'/g
		/builderOptions: {/a\\        electronDist: \'/usr/lib/electron${_electronversion}\',
	" vue.config.js
	export NODE_ENV=development
	yarn install
}
build() {
	cd "$(_get_project_dir)"
	_ensure_local_nvm
	_set_electron_build_env
	_set_yarn_build_env
	export NODE_ENV=production
	yarn run electron:build-linux
	_app_dir="$(_get_app_dir)"
	_delete_other_arch_files
}
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${srcdir}/${pkgname%-git}.sh" "${pkgdir}/usr/bin/${pkgname%-git}"
	install -Dm644 "${srcdir}/${pkgname%-git}.js" -t "${pkgdir}/usr/lib/${pkgname%-git}/resources"
	cp -a "${_app_dir}/resources/." "${pkgdir}/usr/lib/${pkgname%-git}/resources/"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/${pkgname%-git}.desktop" -t "${pkgdir}/usr/share/applications"
}