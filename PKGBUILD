# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=notepad--
_pkgname=NotePad--
pkgver=3.9.3
pkgrel=1
pkgdesc="A text editor written in C++,to eventually surpass Notepad++.一个国产跨平台,轻量级的文本编辑,是替换notepad++的一种选择.其内置强大的代码对比功,让你丢掉付费的beyond compare."
arch=('x86_64')
url="https://gitee.com/cxasm/notepad--"
_ghurl="https://github.com/cxasm/notepad--"
license=('GPL-3.0-or-later')
provides=("${pkgname}")
depends=(
	'glibc'
	'gcc-libs'
	'qt5-base'
)
makedepends=(
	'git'
	'ninja'
	'qt5-tools'
	'qt5-xmlpatterns'
	'qscintilla-qt5'
)
source=("${pkgname}-${pkgver}.tar.gz::${_ghurl}/archive/refs/tags/notepad-v${pkgver}.tar.gz")
sha256sums=('1e590360290597cea60746476e6aafa303d4560d0f68e623a2003d9ddb82acb8')
_get_project_dir() {
	local d
	while IFS= read -r d; do
		[ -f "$d/CMakeLists.txt" ] && { echo "$d"; return; }
	done < <(find "${srcdir}" -maxdepth 2 -mindepth 1 -type d ! -name '.*' 2>/dev/null)
}
_set_build_cache() {
	export HOME="${srcdir}/.home"
	export XDG_CACHE_HOME="${HOME}/.cache"
	export XDG_CONFIG_HOME="${HOME}/.config"
	export XDG_DATA_HOME="${HOME}/.local/share"
	export XDG_STATE_HOME="${HOME}/.local/state"
	mkdir -p "${HOME}" "${XDG_CACHE_HOME}" "${XDG_CONFIG_HOME}" "${XDG_DATA_HOME}" "${XDG_STATE_HOME}"
}
_set_c_build_env() {
	_set_build_cache
	export CCACHE_DIR="${HOME}/.ccache"
	mkdir -p "${CCACHE_DIR}"
}
_generate_icons() {
	local _src="$(_get_project_dir)/src/linux/usr/share/icons/hicolor/128x128/apps/${pkgname}.png" _s _max _last=0 _sizes=()
	_max=$(magick identify -format '%[fx:min(w,h)]' "${_src}") || return 1
	for (( _s=16; _s<=_max; _s*=2 )); do
		_sizes+=("$_s"); _last=$_s; (( _s<=64 && _s*3/2<=_max )) && { _sizes+=("$((_s*3/2))"); _last=$((_s*3/2)); }
	done
	for _s in "${_sizes[@]}"; do
		install -d "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps"; magick "${_src}" -background none -filter Lanczos -resize "${_s}x${_s}^" -gravity center -extent "${_s}x${_s}" -strip -define png:compression-level=9 "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps/${pkgname}.png"
	done
}
prepare() {
	cd "$(_get_project_dir)"
	sed -i "s/intptr_t/__intptr_t/g" src/qscint/src/xmlMatchedTagsHighlighter.cpp
	sed -i "s/intptr_t/__intptr_t/g" src/qscint/src/xmlMatchedTagsHighlighter.h
	sed -i 's/QObject::tr(u8"/QObject::tr("/g' src/plugin/helloworld/helloworldexport.cpp
}
build() {
	cd "$(_get_project_dir)"
	cmake -S . -Bbuild -GNinja -DCMAKE_BUILD_TYPE=None -W no-dev
	ninja -C build
	sed -i -e "
		s/${_pkgname} %F/${pkgname} %F/g
		s/\/usr\/share\/icons\/hicolor\/128x128\/apps\/${pkgname}.png/${pkgname}/g
	" src/linux/usr/share/applications/"${_pkgname}".desktop
	sed -i "s/io.gitee.cxasm.${pkgname}/${pkgname}/g" src/linux/usr/share/metainfo/io.gitee.cxasm."${pkgname}".metainfo.xml
}
package() {
	install -Dm755 "$(_get_project_dir)/build/${_pkgname}" "${pkgdir}/usr/bin/${pkgname}"
	install -Dm644 "$(_get_project_dir)/src/linux/usr/share/applications/${_pkgname}.desktop" \
		"${pkgdir}/usr/share/applications/${pkgname}.desktop"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/src/linux/usr/share/metainfo/io.gitee.cxasm.${pkgname}.metainfo.xml" \
		"${pkgdir}/usr/share/metainfo/${pkgname}.metainfo.xml"
}