# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=bilibili
_pkgver=1.21.2
_subver=1
pkgver="${_pkgver}_${_subver}"
_electronversion=45
_nodeversion=24
pkgrel=1
pkgdesc="Linux version based on Beilai official client porting supports roaming.基于哔哩哔哩官方客户端移植的Linux版本,支持漫游"
arch=(
	'aarch64'
	'x86_64'
)
url="https://www.jysafe.cn/"
_ghurl="https://github.com/msojocs/bilibili-linux"
license=('MIT')
provides=("${pkgname}")
conflicts=(
	"${pkgname}"
)
depends=(
	"electron${_electronversion}"
	'ffmpeg'
	'libappindicator'
	'nodejs'
	'libinput'
)
makedepends=(
	'wget'
	'perl-image-exiftool'
	'asar'
	'unzip'
	'p7zip'
	'npm'
	'nvm'
	'pnpm'
	'git'
	'jq'
)
options=(
	'!strip'
	'!emptydirs'
)
source=(
	"${pkgname}-${pkgver}.tar.gz::${_ghurl}/archive/refs/tags/v${_pkgver}-${_subver}.tar.gz"
	"${pkgname}.js"
	"${pkgname}.sh"
)
sha256sums=('1640d4d4d47b0adf6f782ef3dc2fea6545533e0822533308529255da0c290db4'
            'a110ef36cd7a1bedb46b8d137f3a5e273d11c78cc1d24ce78983319ae70fa218'
            '739eaf5396ac7f1373d907904f068e8a10a18ef91af7c35ca05adbff46322c97')
_get_project_dir() {
	printf '%s\n' "${srcdir}/${pkgname}-linux-${_pkgver}-${_subver}"
}
_ensure_local_nvm() {
	local NVM_DIR="${srcdir}/.nvm"
	source /usr/share/nvm/init-nvm.sh || [[ $? != 1 ]]
	nvm install "${_nodeversion}"
	nvm use "${_nodeversion}"
}
_get_app_dir() {
	printf '%s\n' "$(_get_project_dir)/app"
}
_get_electron_version() {
	_electronversion=$(jq -r '.. | (.electron? // empty) | strings' "$(_get_project_dir)/package.json" 2>/dev/null | sed 's/^[^0-9]*//' | grep -E '^[0-9]' | head -1 | sed 's/\..*//')
	[[ "$_electronversion" =~ ^[0-9] ]] || return 1
	echo -e "Electron version: \033[1;32m${_electronversion}\033[0m"
}
_delete_other_arch_files() {
	_arch_regex='darwin|macos|osx|android|bsd|musl|loong|riscv|win32|win64|ia32'
	_target_dir="${_app_dir}"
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
	export SYSTEM_ELECTRON_VERSION="$(electron${_electronversion} -v | sed 's/^v//')"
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
	mkdir -p "${PNPM_HOME}" "${pnpm_config_cache_dir}" "${pnpm_config_store_dir}" "${pnpm_config_global_dir}" "${pnpm_config_state_dir}" "${COREPACK_HOME}" "${npm_config_cache}"
	export PATH="${PNPM_HOME}:${PATH}"
	local _pkgjson="$(_get_project_dir)/package.json" _ver
	_ver="${_pnpmver:-$(grep -o '"packageManager"[^,]*' "${_pkgjson}" 2>/dev/null | grep -oE 'pnpm@[^"+]+' | head -n1 | sed 's/^pnpm@//')}"
	[ -n "${_ver}" ] || _ver="$(grep -oE '"pnpm"[[:space:]]*:[[:space:]]*"[^"]+"' "${_pkgjson}" 2>/dev/null | grep -oE '[0-9][0-9.]*' | head -n1)"
	[ -n "${_ver}" ] && npm install -g "pnpm@${_ver}" --prefix "${HOME}/.pnpm" --registry "${COREPACK_NPM_REGISTRY}" || :
}
makedepends+=('imagemagick')
_generate_icons() {
	_src="$(_get_project_dir)/res/icons/${pkgname}.svg"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%[fx:min(w,h)]' "$_src") || return 1
	for _size in 16 24 32 48 64 96 128 256 512 1024; do
		((_size <= _max)) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "$_src" -background none -filter Lanczos -resize "${_size}x${_size}^" \
			-gravity center -extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 "${_dir}/${_size}x${_size}/apps/${pkgname%-git}.png"
	done
}
prepare() {
	cd "$(_get_project_dir)" || exit
	_get_electron_version
	sed -i -e "
		s/@electronversion@/${_electronversion}/g
		s/@appname@/${pkgname}/g
	" "${srcdir}/${pkgname}.sh"
	sed -i "s/mkdir tmp/mkdir tmp \&\& cp ..\/..\/..\/.npmrc tmp/g" tools/fix-other.sh
	_ensure_local_nvm
	_set_electron_build_env
	_set_pnpm_build_env
	jq --arg ver "${SYSTEM_ELECTRON_VERSION}" '.devDependencies.electron = $ver' conf/build.json >conf/build.json.tmp && mv conf/build.json.tmp conf/build.json
	export NODE_ENV=development
	pnpm install
}
build() {
	cd "$(_get_project_dir)" || exit
	_ensure_local_nvm
	_set_electron_build_env
	_set_pnpm_build_env
	sed -i '/一次版本校验/,/^fi$/d' tools/update-bilibili.sh
	sh tools/update-bilibili.sh
	sh tools/fix-other.sh
	sh tools/extension.sh
	mv tmp/bili/resources/* app
	_app_dir="$(_get_app_dir)"
	_delete_other_arch_files
}
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"
	install -Dm644 "${srcdir}/${pkgname}.js" -t "${pkgdir}/usr/lib/${pkgname}"
	cp -a "${_app_dir}/." "${pkgdir}/usr/lib/${pkgname}/"
	install -Dm644 "$(_get_project_dir)/res/${pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/license" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}