# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=apk-installer
_pkgname="Apk Installer"
pkgver=2.1.1
_nodeversion=24
pkgrel=1
pkgdesc="Apk installer software, quickly install Apk to mobile phones.一款Apk安装器软件,快速安装Apk至手机。"
arch=('any')
url="https://github.com/zhujiaming/apk-installer"
license=('MIT')
conflicts=("${pkgname}")
depends=(
	'android-sdk-platform-tools'
	'gtk3'
	'gdk-pixbuf2'
	'webkit2gtk-4.1'
)
makedepends=(
	'git'
	'rustup'
	'gendesk'
	'python'
	'jq'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('d57f51e9d324f8b77933e927596a31c7c783efd2eaaaffd40a78f62e2212564f')
_get_project_dir() {
	printf '%s\n' "${srcdir}/${pkgname}-${pkgver}"
}
_get_app_dir() {
	printf '%s\n' "${srcdir}/${pkgname}-${pkgver}/src-tauri/target/release"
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
_ensure_local_nvm() {
	export NVM_DIR="${srcdir}/.nvm"
	source /usr/share/nvm/init-nvm.sh || [[ $? != 1 ]]
	nvm install "${_nodeversion}"
	nvm use "${_nodeversion}"
}
_generate_icons() {
	_src="$(_get_project_dir)/src-tauri/icons/icon.png"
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
	gendesk -f -n -q \
		--pkgname="${pkgname}" \
		--pkgdesc="${pkgdesc}" \
		--categories="Utility" \
		--name="${_pkgname}" \
		--exec="${pkgname} %U"
	_ensure_local_nvm
	_set_npm_build_env
	_set_rust_build_env
	jq '.bundle.active = false | .productName = "apk-installer"' src-tauri/tauri.conf.json > tmp.json && mv tmp.json src-tauri/tauri.conf.json
	install -Dm755 /opt/android-sdk/platform-tools/adb resource/adb/adb
	install -Dm644 /opt/android-sdk/platform-tools/NOTICE.txt resource/adb/NOTICE.txt
	python3 - <<'PY'
from pathlib import Path

path = Path("src-tauri/build.rs")
text = path.read_text()
replacements = [
	(
		'    let windows = env::var("CARGO_CFG_TARGET_OS").unwrap() == "windows";',
		'    let os = env::var("CARGO_CFG_TARGET_OS").unwrap();\n'
		'    let windows = os == "windows";',
	),
	(
		'    } else {\n        let arch = match',
		'    } else if os == "macos" {\n        let arch = match',
	),
	(
		'    }\n    tauri_build::build()',
		'    } else if os == "linux" {\n'
		'        fs::copy(source.join("adb"), out.join("adb")).unwrap();\n'
		'    } else {\n'
		'        panic!("Unsupported target OS: {os}");\n'
		'    }\n'
		'    tauri_build::build()',
	),
]
for old, new in replacements:
	if new in text:
		continue
	if old not in text:
		raise SystemExit(f"Unexpected build.rs content: {old!r}")
	text = text.replace(old, new, 1)
path.write_text(text)
PY
	rustup update stable
	rustup default stable
	NODE_ENV=development
	npm ci
}
build() {
	cd "$(_get_project_dir)"
	_ensure_local_nvm
	_set_npm_build_env
	_set_rust_build_env
	export NODE_ENV=production
	npm run build
}
package() {
	install -Dm755 "$(_get_app_dir)/${pkgname%-git}" -t "${pkgdir}/usr/bin"
	install -d "${pkgdir}/usr/lib/${pkgname}/tools"
	ln -s /opt/android-sdk/platform-tools/adb "${pkgdir}/usr/lib/${pkgname}/tools/adb"
	install -Dm644 "$(_get_project_dir)/src-tauri/tools/NOTICE.txt" "${pkgdir}/usr/lib/${pkgname}/tools/NOTICE.txt"
	install -Dm644 "$(_get_project_dir)/${pkgname%-git}.desktop" -t "${pkgdir}/usr/share/applications"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}