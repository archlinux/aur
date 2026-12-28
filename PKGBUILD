# Maintainer: Klaus Alexander Seiﬆrup <klaus at seistrup dot dk>
pkgname=dooble-git
_pkgname=Dooble
pkgver=2026.12.25.r1.ga632253
pkgrel=1
pkgdesc="Web browser based on QtWebEngine"
arch=('x86_64')
url="https://textbrowser.github.io/dooble"
_ghurl="https://github.com/textbrowser/dooble"
license=('LicenseRef-custom')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
depends=(
	'gpgme'
	'qt5-base'
	'qt5-declarative'
	'qt5-webengine'
)
optdependes=(
	'bzip2: needed in plugins/multimedia/libffmpegmediaplugin.so'
)
makedepends=(
	'qt6-base'
	'qt6-charts'
)
source=(
	"${pkgname//-/.}::git+${_ghurl}.git"
	"${pkgname//-/.}-dictionaries::git+https://github.com/textbrowser/dooble-dictionaries"
	"${pkgname%-git}.sh"
)
sha256sums=('SKIP'
			'SKIP'
			'0a3da9eefe26c92eea78d805d61e1033a81163dfce738a220fdd16ee076aa6b8')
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
prepare() {
	cd "$(_get_project_dir)"
	sed -i -e "
		s/@appname@/${pkgname%-git}/g
		s/@runname@/${_pkgname}/g
	" "${srcdir}/${pkgname%-git}.sh"
	export DOOBLE_DICTIONARIES_DIRECTORY="$(_get_project_dir)-dictionaries/Dictionaries"
	sed -i "s/^Exec=.*/Exec=${pkgname%-git} %U/g" Distributions/"${pkgname%-git}".desktop
	sed -i "/-Werror/d" "${pkgname%-git}.pro"
	sed -i \
		-e '/^void dooble_web_engine_page::resize_certificate_error_widget/i\
#endif' \
		-e '/^void dooble_web_engine_page::connect_certificate_error_signals/i\
#if (QT_VERSION >= QT_VERSION_CHECK(6, 0, 0))' \
		Source/dooble_web_engine_page.cc
	cd "$(_get_project_dir)/Translations"
	ln -sf qtbase_zh_CN.qm dooble_zh_CN.qm
	ln -sf dooble_zh_CN_simple.ts dooble_zh_CN.ts
}
build() {
	cd "$(_get_project_dir)"
	qmake -o Makefile "${pkgname%-git}.pro"
	make
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-git}.sh" "${pkgdir}/usr/bin/${pkgname%-git}"
	install -Dm755 "$(_get_project_dir)/${_pkgname}" -t "${pkgdir}/usr/lib/${pkgname%-git}"
	cp -a "$(_get_project_dir)/"{Charts,Contributions,Data,Distributions,Documentation,Icons,Translations,UI} \
		"${pkgdir}/usr/lib/${pkgname%-git}"
	cp -a "$(_get_project_dir)-dictionaries/Dictionaries" "${pkgdir}/usr/lib/${pkgname%-git}"
	install -Dm644 "$(_get_project_dir)/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
	install -Dm644 "$(_get_project_dir)/Icons/Logo/${pkgname%-git}.png" -t "${pkgdir}/usr/share/pixmaps"
	install -Dm644 "$(_get_project_dir)/Distributions/${pkgname%-git}.desktop" -t "${pkgdir}/usr/share/applications"
}