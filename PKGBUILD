# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=jlivertool
_pkgname=JLiverTool
pkgver=3.3.0
pkgrel=1
pkgdesc="Simple Bilibili Danmaku Tool.Bilibili 弹幕机."
arch=('any')
url="http://jlivertool.xinrea.cn/"
_ghurl="https://github.com/Xinrea/JLiverTool"
license=('MIT')
provides=("${pkgname}")
conflicts=("${pkgname}")
depends=(
	'xdotool'
	'gdk-pixbuf2'
	'gtk3'
	'openssl-3'
	'libxkbcommon-x11'
)
makedepends=(
	'curl'
	'git'
	'rustup'
)
source=(
	"${pkgname}-${pkgver}.tar.gz::${_ghurl}/archive/refs/tags/v${pkgver}.tar.gz"
	"${pkgname}.sh"
)
sha256sums=('ebd7ae7da338d35035c4e18d95e8f0e9ef8515cb59101ef708a8e433677a8eda'
			'a46613b6df5ea182d243b68fa5ed3df97f307cf9d81788c9ff4c0e1d6f671dfe')
_get_project_dir() {
	local d
	while IFS= read -r d; do
		[ -f "$d/Cargo.toml" ] && [ -d "$d/.github" ] && { echo "$d"; return; }
	done < <(find "${srcdir}" -maxdepth 1 -mindepth 1 -type d ! -name '.*')
}
_set_rust_build_env() {
	export HOME="${srcdir}/.home"
	export CARGO_HOME="${HOME}/.cargo"
	export CARGO_NET_GIT_FETCH_WITH_CLI=true
	export CARGO_NET_RETRY=5
	export CARGO_HTTP_MULTIPLEXING=false
	export CARGO_INCREMENTAL=0
	export CARGO_TERM_COLOR=never
	export CARGO_PROFILE_RELEASE_STRIP=symbols
	mkdir -p "${HOME}" "${CARGO_HOME}"
}
_generate_icons() {
	local _src="$(_get_project_dir)/icons/icon.png" _s _max _last=0 _sizes=()
	_max=$(magick identify -format '%[fx:min(w,h)]' "${_src}") || return 1
	for (( _s=16; _s<=_max; _s*=2 )); do
		_sizes+=("$_s"); _last=$_s; (( _s<=64 && _s*3/2<=_max )) && { _sizes+=("$((_s*3/2))"); _last=$((_s*3/2)); }
	done
	(( _max > _last )) && _sizes+=("$_max")
	for _s in "${_sizes[@]}"; do
		install -d "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps"; magick "${_src}" -background none -filter Lanczos -resize "${_s}x${_s}^" -gravity center -extent "${_s}x${_s}" -strip -define png:compression-level=9 "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps/${pkgname}.png"
	done
}
prepare() {
	cd "$(_get_project_dir)"
	_set_rust_build_env
	sed -i 's/channel = ".*"/channel = "stable"/' rust-toolchain.toml
	rustup update stable
	rustup default stable
}
build() {
	cd "$(_get_project_dir)"
	_set_rust_build_env
	cargo build --release -p "${pkgname}"
}
package() {
	install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"
	install -Dm755 -d "${pkgdir}/usr/lib/${pkgname}/lib"
	install -Dm755 "$(_get_project_dir)/target/release/${pkgname}" -t  "${pkgdir}/usr/lib/${pkgname}"
	ln -sf "/usr/lib/libxdo.so.4" "${pkgdir}/usr/lib/${pkgname}/lib/libxdo.so.3"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/linux/${pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "$(_get_project_dir)/LICENSE.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}