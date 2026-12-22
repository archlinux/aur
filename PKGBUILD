# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=wubi-dict-editor
_zhname='五笔码表助手'
pkgver=1.5.4
_electronversion=28
_nodeversion=20
pkgrel=1
pkgdesc="Five Pen Watch Assistant for Rime.五笔码表助手 for Rime."
arch=('x86_64')
url="https://github.com/KyleBing/wubi-dict-editor"
license=('GPL-3.0-only')
conflicts=("${pkgname}")
depends=(
	"electron${_electronversion}-bin"
)
makedepends=(
	'npm'
	'yarn'
	'nvm'
	'gendesk'
	'libicns'
	'git'
	'jq'
	'zip'
)
optdepends=(
	'ibus-rime: Rime input method framework for IBus'
	'fcitx5-rime: Rime input method framework for Fcitx5'
)
options=(
	'!emptydirs'
)
source=(
	"${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
	"${pkgname}.js"
	"${pkgname}.sh"
)
sha256sums=('210a7a21de6b620dcaf5518dae06fa4c850552a08f9371725a0a21475b36a0c3'
            'a110ef36cd7a1bedb46b8d137f3a5e273d11c78cc1d24ce78983319ae70fa218'
            '739eaf5396ac7f1373d907904f068e8a10a18ef91af7c35ca05adbff46322c97')
_get_project_dir() {
	printf '%s\n' "${srcdir}/${pkgname}-${pkgver}"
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
		-o \( -type f -iregex '.*/(app-update\.yml|default_app\.asar|package-type|apparmor-profile)$' \) \) -prune -exec rm -rf -- {} +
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
	[[ -f "${_p}/yarn.lock" ]] && grep -q 'registry.yarnpkg.com' "${_p}/yarn.lock" && sed -i "s|https://registry.yarnpkg.com/|${_r%/}|g" "${_p}/yarn.lock" || :
}
_use_local_electron_for_forge() {
	_arch=$([[ "${CARCH}" == "aarch64" ]] && echo arm64 || [[ "${CARCH}" == "armv7h" ]] && echo armv7l || echo x64)
	_zd="${srcdir}/electron-zips"
	_zf="${_zd}/electron-v${SYSTEM_ELECTRON_VERSION}-linux-${_arch}.zip"
	mkdir -p "${_zd}"
	rm -f "${_zf}"
	( cd "${ELECTRON_DIST}" && find . \( -type f -o -type l \) -readable -print | zip -@ -0 -q -y "${_zf}" )
	[[ -s "${_zf}" ]] || { echo "ERROR: Failed to generate electron zip (directory not readable?)"; return 1; }
	find . -name "forge.config.*" ! -path "*/node_modules/*" -print0 | while IFS= read -r -d '' _cfg; do
		sed -i "/packagerConfig:[[:space:]]*{/a\\    electronZipDir: '${_zd}',\\n    overwrite: true," "${_cfg}"
	done
}
makedepends+=('imagemagick')
_generate_icons() {
	_src="$(_get_project_dir)/assets/img/appIcon/appIcon_1024x1024x32.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%[fx:min(w,h)]' "$_src") || return 1
	[[ "${_src}" == *.svg ]] && install -Dm644 "${_src}" "${_dir}/scalable/apps/${pkgname%-bin}.svg"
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
	_get_electron_version
	sed -i -e "
		s/@electronversion@/${_electronversion}/g
		s/@appname@/${pkgname}/g
	" "${srcdir}/${pkgname}.sh"
	gendesk -q -f -n \
		--pkgname="${pkgname}" \
		--pkgdesc="${pkgdesc}" \
		--categories="Utility" \
		--name="${pkgname}" \
		--genericname="${_zhname} for Rime" \
		--exec="${pkgname} %U" \
		--custom="Name[zh_CN]=${_zhname}"
	_ensure_local_nvm
	_set_build_env
	icns2png  -d 32 -x assets/img/appIcon/appIcon.icns -o assets/img/appIcon/
	cp assets/img/appIcon/appIcon_16x16x32.png assets/img/appIcon/appicon.png
	jq --arg ver "${SYSTEM_ELECTRON_VERSION}" '.devDependencies.electron = $ver' package.json > package.json.tmp && mv package.json.tmp package.json
	rm -rf package-lock.json yarn.lock
	export NODE_ENV=development
	yarn install
	_use_local_electron_for_forge
}
build() {
	cd "$(_get_project_dir)"
	_ensure_local_nvm
	_set_build_env
	export NODE_ENV=production
	yarn run package
	_app_dir="$(_get_app_dir)"
	_delete_other_arch_files
}
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"
	install -Dm644 "${srcdir}/${pkgname}.js" -t "${pkgdir}/usr/lib/${pkgname}"
	cp -a "${_app_dir}/resources/." "${pkgdir}/usr/lib/${pkgname}/"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/${pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "$(_get_project_dir)/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}