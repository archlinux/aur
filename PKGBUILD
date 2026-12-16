# Maintainer: Frestein <fresteinart@gmail.com>

pkgname=lem-webview-nightly
pkgver=nightly.latest.r0.g96b8faa57
pkgrel=9
pkgdesc="Common Lisp editor/IDE with WebKit GUI frontend (nightly build)"
arch=('x86_64')
url="https://github.com/lem-project/lem"
license=('MIT')
depends=('sbcl' 'webkit2gtk-4.1' 'gtk3' 'enchant' 'tree-sitter' 'libvterm')
makedepends=('git' 'qlot')
optdepends=('fd: for fuzzy file search')
provides=('lem-webview')
conflicts=('lem' 'lem-nightly' 'lem-webview' 'lem-ncurses' 'lem-sdl2' 'lem-sdl3-nightly')
options=('!strip')
source=("${pkgname}::git+https://github.com/lem-project/lem.git#tag=nightly-latest"
	"terminal-runtime-path.patch")
sha256sums=('SKIP'
	'fe8c16975378d2b8bc91ff48795cbe172f24f7ac5b1b83f944b6ed3feb0cece0')

pkgver() {
	cd "${pkgname}"
	git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	cd "${pkgname}"
	patch -Np1 -i "$srcdir/terminal-runtime-path.patch"
}

build() {
	cd "${pkgname}"
	sed -i 's|^(sb-ext:save-lisp-and-die|(setf cffi:*foreign-library-directories* (list #p"/usr/lib/lem/"))\n\n(sb-ext:save-lisp-and-die|' scripts/build-*.lisp
	grep -Fq '(setf cffi:*foreign-library-directories* (list #p"/usr/lib/lem/"))' scripts/build-*.lisp || return 1
	make webview
	ts_wrapper=$(find -L .qlot -path '*/tree-sitter-cl-*/c-wrapper/ts-wrapper.c' -print -quit)
	cc -shared -fPIC -o libts-wrapper.so "$ts_wrapper" -ltree-sitter
}

check() {
	cd "${pkgname}"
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
	cd "${pkgname}"
	install -Dm644 LICENCE -t "$pkgdir/usr/share/licenses/$pkgname/"
	install -Dm755 lem "${pkgdir}/usr/bin/lem"
	install -Dm755 extensions/terminal/lib/linux/x64/terminal.so \
		"${pkgdir}/usr/lib/lem/terminal.so"
	async_lib=$(find -L .qlot -path '*/async-process-*/static/x86_64/Linux/libasyncprocess.so' -print -quit)
	install -Dm755 "$async_lib" "${pkgdir}/usr/lib/lem/libasyncprocess.so"
	install -Dm755 libts-wrapper.so "${pkgdir}/usr/lib/lem/libts-wrapper.so"
	webview_lib=$(find -L .qlot -path '*/webview-*/lib/linux/x64/libwebview.so.0.12.0' -print -quit)
	install -Dm755 "$webview_lib" "${pkgdir}/usr/lib/lem/libwebview.so.0.12.0"
	install -Dm644 scripts/install/lem-webview.desktop \
		"${pkgdir}/usr/share/applications/lem-webview.desktop"
	sed -i 's|/usr/local/bin/lem|/usr/bin/lem|' \
		"${pkgdir}/usr/share/applications/lem-webview.desktop"
	install -Dm644 scripts/install/lem.svg \
		"${pkgdir}/usr/share/icons/hicolor/scalable/apps/lem.svg"
}

# vim:set ts=2 sw=2 et:
