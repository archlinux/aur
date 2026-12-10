# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=smartsub-git
_pkgname=SmartSub
_zhsname='妙幕'
pkgver=3.13.0.r0.g37e79ea
_electronversion=30
_nodeversion=20
pkgrel=1
pkgdesc="Free, open-source desktop app to generate, translate, dub & burn video subtitles — local Whisper speech-to-text, AI dubbing & voice cloning, offline, GPU-accelerated."
arch=('x86_64')
url="https://smartsub.linxiaodong.com/"
_ghurl="https://github.com/buxuku/SmartSub"
license=('MIT')
conflicts=("${pkgname%-git}")
provides=("${pkgname%-git}=${pkgver%.r*}")
depends=(
	"electron${_electronversion}"
	#'python-openai-whisper'
	'ffmpeg'
	'nodejs'
)
makedepends=(
	'gendesk'
	'npm'
	'nvm'
	'git'
	'yarn'
	'jq'
)
source=(
	"${pkgname%-git}.git::git+${_ghurl}"
	"${pkgname%-git}.js"
	"${pkgname%-git}.sh"
)
sha256sums=('SKIP'
			'562897be8a17076176f8d985c0d7bc1c685f2e7c9b3a932339ce015963243627'
			'ace275e253744ca62d2572776df26b947f3c89616239985003126db635fc300e')
_get_project_dir() {
	local _n=${source[0]%%::*}
	[[ ${_n} == "${source[0]}" ]] && { _n=${_n##*/}; _n=${_n%.git}; }
	_n=${_n%.tar.gz}; _n=${_n%.tgz}; _n=${_n%.tar.xz}; _n=${_n%.zip}
	printf '%s\n' "${srcdir}/${_n}"
}
pkgver() {
	cd "$(_get_project_dir)" || return 1
	local _t _n _s
	_t=$(git tag | grep -iE '^v?[0-9]+(\.[0-9]+)+$' | sort -rVf | head -n1)
	_n=$(git rev-list --count "${_t:+$_t..}HEAD")
	_s=$(git rev-parse --short=7 HEAD)
	[[ -n $_t ]] && printf '%s.r%s.g%s\n' "${_t#[vV]}" "$_n" "$_s" || printf 'r%s.%s\n' "$_n" "$_s"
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
	local _v=$(find "$(_get_project_dir)" -name package.json ! -path '*/node_modules/*' -exec jq -r '.. | (.electron? // empty) | strings' {} + 2>/dev/null | sed 's/^[^0-9]*//' | grep -E '^[0-9]' | head -1 | sed 's/\..*//')
	_v=${_v:-$(grep -hoE 'electron[@":][^0-9]*[0-9]+\.[0-9.]+' "$(_get_project_dir)"/*lock* 2>/dev/null | grep -oE '[0-9]+\.[0-9.]+' | head -1 | sed 's/\..*//')}
	[[ "$_v" =~ ^[0-9] ]] || return 1
	(( ${_v} == _electronversion )) && echo -e "\033[1;32mElectron version: ${_v}\033[0m" || echo -e "\033[1;31mElectron version: ${_v} (expected ${_electronversion})\033[0m"
}
_delete_other_arch_files() {
	local a r='darwin|macos|osx|android|bsd|musl|loong|riscv|win32|win64|ia32' x; a="$(_get_app_dir)"
	[[ -d $a/resources ]] && a+=/resources
	[[ ${CARCH:-} == aarch64 ]] && r+='|x64|amd64|x86_64' || r+='|arm64|aarch64|armv[67]l?'
	x=".*/([^/]*[^[:alnum:]])?($r)([^[:alnum:]].*)?$"
	find "$a" -mindepth 1 -regextype posix-extended \
		\( -ipath '*/assets/*' -o -ipath '*/icons/*' -o -ipath '*/locales/*' -o -ipath '*.appiconset*' -o -ipath '*.iconset*' \) -prune -o \
		\( \( -type d -o \( -type f \( -name '*.node' -o -name '*.so*' -o -name '*.dll' -o -name '*.dylib' -o -name '*.exe' -o -name '*.lib' \) \) \) -iregex "$x" \
		-o \( -type f -iregex '.*/resources/(app-update\.yml|default_app\.asar|package-type|apparmor-profile)$' \) \) -prune -exec rm -rf -- {} +
}
_set_electron_build_env() {
	export ELECTRON_DIST="/usr/lib/electron${_electronversion}"
	export ELECTRON_OVERRIDE_DIST_PATH="${ELECTRON_DIST}"
	export ELECTRON_SKIP_BINARY_DOWNLOAD=1
	export ELECTRON_BUILDER_OFFLINE=true
	export SYSTEM_ELECTRON_VERSION="$(<"${ELECTRON_DIST}/version")"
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
			YARN_NETWORK_TIMEOUT=600000 YARN_CHILD_CONCURRENCY="$(nproc)" YARN_FROZEN_LOCKFILE=true YARN_IGNORE_ENGINES=true \
			YARN_PRODUCTION=false YARN_REGISTRY="${_r}"
	fi
	mkdir -p "${YARN_CACHE_FOLDER}" "${COREPACK_HOME}" "${npm_config_cache}" "${YARN_GLOBAL_FOLDER}"
	[[ -f "${_p}/yarn.lock" ]] && grep -q 'registry.yarnpkg.com' "${_p}/yarn.lock" && sed -i "s|https://registry.yarnpkg.com/|${_r%/}/g" "${_p}/yarn.lock" || :
}
makedepends+=('imagemagick')
_generate_icons() {
	local _src="$(_get_project_dir)/resources/icon.png" _s _max _size
	local _dir="${pkgdir}/usr/share/icons/hicolor"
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
	sed -i -e "
		s/@electronversion@/${_electronversion}/g
		s/@appname@/${pkgname%-git}/g
	" "${srcdir}/${pkgname%-git}.sh"
	_get_electron_version
	gendesk -q -f -n \
		--pkgname="${pkgname%-git}" \
		--pkgdesc="${pkgdesc}" \
		--categories="AudioVideo" \
		--name="${_pkgname}" \
		--custom=Name[zh_CN]="${_zhsname}" \
		--exec="${pkgname%-git} %U"
	_ensure_local_nvm
	_set_electron_build_env
	_set_yarn_build_env
	jq --arg ver "${SYSTEM_ELECTRON_VERSION}" '.devDependencies.electron = $ver' package.json > package.json.tmp && mv package.json.tmp package.json
	find main -type f -exec sed -i "s/process.resourcesPath/\'\/usr\/lib\/${pkgname%-git}\'/g" {} +
	find ./ -type f \( -name "package-lock.json" -o -name "yarn.lock" \) -exec rm -rf {} +
	export NODE_ENV=development
	yarn install
	yarn sherpa:fetch
	curl -L -o "${srcdir}/addon-linux-x64.node" \
		"https://github.com/buxuku/whisper.cpp/releases/download/latest/addon-linux-x64.node"
	curl -L -o "${srcdir}/addon-linux-vulkan.node.gz" \
		"https://github.com/buxuku/whisper.cpp/releases/download/latest/addon-linux-vulkan.node.gz"
	cp "${srcdir}/addon-linux-x64.node" extraResources/addons/addon.node
	gunzip -c "${srcdir}/addon-linux-vulkan.node.gz" > extraResources/addons/addon.vulkan.node
	BUILD_PLATFORM=linux BUILD_ARCH=x64 node scripts/inject-build-info.js
}
build() {
	cd "$(_get_project_dir)"
	_ensure_local_nvm
	_set_electron_build_env
	_set_yarn_build_env
	export NODE_ENV=production
	yarn run build
	yarn electron-builder --linux dir -c.electronDist="${ELECTRON_DIST}" --config=electron-builder.yml
	_delete_other_arch_files
	ln -sf "/usr/bin/ffmpeg" "$(_get_app_dir)/resources/app.asar.unpacked/node_modules/ffmpeg-static/ffmpeg"
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-git}.sh" "${pkgdir}/usr/bin/${pkgname%-git}"
	install -Dm644 "${srcdir}/${pkgname%-git}.js" -t "${pkgdir}/usr/lib/${pkgname%-git}"
	cp -a "$(_get_app_dir)/resources/." "${pkgdir}/usr/lib/${pkgname%-git}/"
	install -Dm644 "$(_get_project_dir)/${pkgname%-git}.desktop" -t "${pkgdir}/usr/share/applications"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}