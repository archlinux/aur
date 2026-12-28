# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=notepad--
_pkgname=NotePad--
pkgver=3.9.4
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
sha256sums=('bc8f7288ef32428fd3747b2748e2c23b2b626db2549c55403497db5c3ce18b04')
_get_project_dir() {
	printf '%s\n' "${srcdir}/${pkgname}-${pkgname//--/}-v${pkgver}"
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
makedepends+=('imagemagick')
_generate_icons() {
	_src="$(_get_project_dir)/src/linux/usr/share/icons/hicolor/128x128/apps/${pkgname}.png"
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
	sed -i "s/intptr_t/__intptr_t/g" src/qscint/src/xmlMatchedTagsHighlighter.cpp
	sed -i "s/intptr_t/__intptr_t/g" src/qscint/src/xmlMatchedTagsHighlighter.h
	sed -i 's/QObject::tr(u8"/QObject::tr("/g' src/plugin/helloworld/helloworldexport.cpp
}
build() {
	cd "$(_get_project_dir)"
	cmake -S . -Bbuild -GNinja -DCMAKE_BUILD_TYPE=None -W no-dev
	ninja -C build
	sed -i -e "
		s/^Exec=.*/Exec=${pkgname} %F/g
		s/^Icon=.*/Icon=${pkgname}/g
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