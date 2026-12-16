# Maintainer: Frestein <fresteinart@gmail.com>

pkgname=lem
pkgver=2.3.0
pkgrel=7
pkgdesc='Common Lisp editor/IDE with ncurses frontend'
arch=('x86_64')
url='https://github.com/lem-project/lem'
license=('MIT')
depends=('sbcl' 'ncurses')
makedepends=('git' 'qlot')
optdepends=('fd: for fuzzy file search')
conflicts=('lem-webview' 'lem-webview-nightly' 'lem-nightly' 'lem-sdl2' 'lem-sdl3-nightly')
options=('!strip')
source=("${pkgname}-${pkgver}::git+https://github.com/lem-project/lem.git#tag=v${pkgver}"
	"terminal-runtime-path.patch")
sha256sums=('a59fe4b3f9f214b7e8e308649a60f94b4acbde695f2aaa73fbb0444ce67b89b1'
	'2683ee180da9f5f4a569b25a8a5161bc526f14d2f5d98dbf854efc93a379f972')

prepare() {
	cd "${pkgname}-${pkgver}"
	patch -Np1 -i "$srcdir/terminal-runtime-path.patch"
}

build() {
	cd "${pkgname}-${pkgver}"
	sed -i 's|^(sb-ext:save-lisp-and-die|(setf cffi:*foreign-library-directories* (list #p"/usr/lib/lem/"))\n\n(sb-ext:save-lisp-and-die|' scripts/build-*.lisp
	grep -Fq '(setf cffi:*foreign-library-directories* (list #p"/usr/lib/lem/"))' scripts/build-*.lisp || return 1
	make ncurses
}

check() {
	cd "${pkgname}-${pkgver}"
	test -d extensions/terminal/lib
	mv extensions/terminal/lib extensions/terminal/lib.hidden
	if timeout 10 ./lem --version; then
		status=0
	else
		status=$?
	fi
	mv extensions/terminal/lib.hidden extensions/terminal/lib
	return "$status"
}

package() {
	cd "${pkgname}-${pkgver}"
	install -Dm644 LICENCE -t "$pkgdir/usr/share/licenses/$pkgname/"
	install -Dm755 lem "${pkgdir}/usr/bin/lem"
	install -Dm755 extensions/terminal/lib/linux/x64/terminal.so \
		"${pkgdir}/usr/lib/lem/terminal.so"
	async_lib=$(find -L .qlot -path '*/async-process-*/static/x86_64/Linux/libasyncprocess.so' -print -quit)
	install -Dm755 "$async_lib" "${pkgdir}/usr/lib/lem/libasyncprocess.so"
	install -Dm644 scripts/install/lem-ncurses.desktop \
		"${pkgdir}/usr/share/applications/lem.desktop"
	sed -i 's|/usr/local/bin/lem|/usr/bin/lem|' \
		"${pkgdir}/usr/share/applications/lem.desktop"
	install -Dm644 scripts/install/lem.svg \
		"${pkgdir}/usr/share/icons/hicolor/scalable/apps/lem.svg"
}

# vim:set ts=2 sw=2 et:
