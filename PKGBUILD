# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=mailspring-git
_pkgname=Mailspring
pkgver=2.0.3.r0.gc1b76cb
_electronversion=45
_nodeversion=24
pkgrel=1
pkgdesc="A beautiful, fast and fully open source mail client."
arch=('x86_64')
url="https://getmailspring.com/"
_ghurl="https://github.com/Foundry376/Mailspring"
license=('GPL-3.0-or-later')
conflicts=("${pkgname%-git}")
provides=("${pkgname%-git}=${pkgver%.r*}")
depends=(
	"electron${_electronversion}"
	'krb5'
	'db5.3'
	'openssl-3'
	'vulkan-icd-loader'
	'nodejs'
	'ctemplate'
)
makedepends=(
	'npm'
	'git'
	'nvm'
	'gendesk'
	'jq'
	'cmake'
	'autoconf'
	'automake'
	'libtool'
	'pkgconf'
	'tidy'
	'ctemplate'
	'cyrus-sasl'
	'icu'
)
source=(
	"${pkgname//-/.}::git+${_ghurl}.git"
	"${pkgname%-git}.js"
	"${pkgname%-git}.sh"
)
options=('!strip')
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
_set_npm_build_env() {
	_set_build_cache
	export npm_config_cache="${HOME}/.npm_cache"
	export COREPACK_NPM_REGISTRY="${COREPACK_NPM_REGISTRY:-${NPM_CONFIG_REGISTRY:-https://registry.npmjs.org}}"
	export COREPACK_HOME="${HOME}/.corepack"
	export npm_config_audit=false
	local _nodever; _nodever=$(node -v | sed 's/^v//')
	export npm_config_nodedir="${srcdir}/.nvm/versions/node/v${_nodever}"
	export npm_config_registry="${NPM_CONFIG_REGISTRY:-${npm_config_registry:-https://registry.npmjs.org}}"
	mkdir -p "${npm_config_cache}" "${COREPACK_HOME}"
}
_set_c_build_env() {
	_set_build_cache
	export CCACHE_DIR="${HOME}/.ccache"
	mkdir -p "${CCACHE_DIR}"
}
_build_mailsync() {
	_set_c_build_env
	local _etpan_prefix _msdir _appdir
	_msdir="$(_get_project_dir)/mailsync"
	_etpan_prefix="${srcdir}/libetpan-build"
	_appdir="$(_get_project_dir)/app"
	export CPATH="${_etpan_prefix}/include${CPATH:+:${CPATH}}"
	export LIBRARY_PATH="${_etpan_prefix}/lib${LIBRARY_PATH:+:${LIBRARY_PATH}}"
	cd "${_msdir}/Vendor/libetpan"
	NOCONFIGURE=1 ./autogen.sh
	./configure --prefix="${_etpan_prefix}" --enable-static --with-openssl
	make -j"$(nproc)"
	make install
	cd "${_msdir}/Vendor/mailcore2"
	mkdir -p build
	cd build
	cmake .. -DCMAKE_PREFIX_PATH="${_etpan_prefix}" -DCMAKE_BUILD_TYPE=Release
	make MailCore
	cd "${_msdir}"
	cmake . -DCMAKE_PREFIX_PATH="${_etpan_prefix}" -DCMAKE_BUILD_TYPE=Release
	make
	install -Dm755 "${_msdir}/mailsync" "${_appdir}/mailsync.bin"
	cat > "${_appdir}/mailsync" <<'EOF'
#!/bin/bash
set -e
set -o pipefail
SCRIPTPATH="$( cd "$(dirname "$0")" >/dev/null 2>&1 ; pwd -P )"
export SASL_PATH="/usr/lib/sasl2"
export LD_LIBRARY_PATH="${SCRIPTPATH}:${LD_LIBRARY_PATH}"
exec "${SCRIPTPATH}/mailsync.bin" "$@"
EOF
	chmod 755 "${_appdir}/mailsync"
}
makedepends+=('imagemagick')
_generate_icons() {
	_src="$(_get_project_dir)/app/build/resources/linux/icons/512.png"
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
	_ensure_local_nvm
	_set_electron_build_env
	_set_npm_build_env
	git submodule update --depth=1 --init --recursive
	sed -i "/await createRpmInstaller/d" app/build/build.js
	sed -i "1a exit 0" app/script/mkdeb
	jq --arg ver "${SYSTEM_ELECTRON_VERSION}" '.devDependencies.electron = $ver' package.json > package.json.tmp && mv package.json.tmp package.json
	sed -i "s/tmpdir,/tmpdir,\n    electronDist: process.env.ELECTRON_DIST,/" app/build/build.js
	export NODE_ENV=development
	npm install
	_build_mailsync
}
build() {
	cd "$(_get_project_dir)"
	_ensure_local_nvm
	_set_npm_build_env
	export NODE_ENV=production
	npm run build
	_app_dir="$(_get_app_dir)"
	_delete_other_arch_files
}
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${srcdir}/${pkgname%-git}.sh" "${pkgdir}/usr/bin/${pkgname%-git}"
	install -Dm644 "${srcdir}/${pkgname%-git}.js" -t "${pkgdir}/usr/lib/${pkgname%-git}/resources"
	cp -a "${_app_dir}/resources/." "${pkgdir}/usr/lib/${pkgname%-git}/resources/"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/app/dist/${_pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "$(_get_project_dir)/app/dist/${pkgname%-git}.metainfo.xml" -t "${pkgdir}/usr/share/metainfo"
}