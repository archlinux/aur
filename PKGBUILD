# Maintainer: Frestein <fresteinart@gmail.com>

pkgname=lem-webview-nightly
pkgver=nightly.latest.r0.g96b8faa57
pkgrel=12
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
	"terminal-runtime-path.patch"
	"webview-init-hook.patch"
	"webview-runtime-path.patch")
sha256sums=('SKIP'
	'2683ee180da9f5f4a569b25a8a5161bc526f14d2f5d98dbf854efc93a379f972'
	'0b7a21ac8e5587778f7b94f5e8bf1e518e9085cd6b70a29f0cc6c0e12fe4d139'
	'0ca274cf8bb39d40a2a5c28442bd2365ba185aa4129975da4fb19cc2226d3048')

pkgver() {
	cd "${pkgname}"
	git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	cd "${pkgname}"
	patch -Np1 -i "$srcdir/terminal-runtime-path.patch"
	patch -Np1 -i "$srcdir/webview-init-hook.patch"
}

build() {
	cd "${pkgname}"
	sed -i 's|^(sb-ext:save-lisp-and-die|(setf cffi:*foreign-library-directories* (list #p"/usr/lib/lem/"))\n\n(sb-ext:save-lisp-and-die|' scripts/build-*.lisp
	grep -Fq '(setf cffi:*foreign-library-directories* (list #p"/usr/lib/lem/"))' scripts/build-*.lisp || return 1
	qlot install
	webview_lisp=$(find -L .qlot -path '*/webview-*/webview.lisp' -print -quit)
	test -n "$webview_lisp"
	patch -Np1 --ignore-whitespace -d "$(dirname "$webview_lisp")" -i "$srcdir/webview-runtime-path.patch"
	make terminal-lib
	sbcl --dynamic-space-size 4GiB --noinform --no-sysinit --no-userinit \
		--load .qlot/setup.lisp --load scripts/build-webview.lisp
	ts_wrapper=$(find -L .qlot -path '*/tree-sitter-cl-*/c-wrapper/ts-wrapper.c' -print -quit)
	cc -shared -fPIC -o libts-wrapper.so "$ts_wrapper" -ltree-sitter
}

check() {
	cd "${pkgname}"
	test -d extensions/terminal/lib
	mv extensions/terminal/lib extensions/terminal/lib.hidden
	webview_lib=$(find -L .qlot -path '*/webview-*/lib/linux/x64/libwebview.so*' -print -quit)
	if [ -n "$webview_lib" ]; then
		webview_dir=$(dirname "$webview_lib")
		mv "$webview_dir" "$webview_dir.hidden"
	fi
	if timeout 10 ./lem --version; then
		status=0
	else
		status=$?
	fi
	if [ -n "${webview_dir:-}" ] && [ -d "$webview_dir.hidden" ]; then
		mv "$webview_dir.hidden" "$webview_dir"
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
	webview_lib=$(find -L .qlot -path '*/webview-*/lib/linux/x64/libwebview.so*' -type f -print -quit)
	if [ -z "$webview_lib" ]; then
		echo "webview shared library not found in .qlot" >&2
		return 1
	fi
	install -Dm755 "$webview_lib" "${pkgdir}/usr/lib/lem/$(basename "$webview_lib")"
	install -Dm644 scripts/install/lem-webview.desktop \
		"${pkgdir}/usr/share/applications/lem-webview.desktop"
	sed -i 's|/usr/local/bin/lem|/usr/bin/lem|' \
		"${pkgdir}/usr/share/applications/lem-webview.desktop"
	install -Dm644 scripts/install/lem.svg \
		"${pkgdir}/usr/share/icons/hicolor/scalable/apps/lem.svg"
}

# vim:set ts=2 sw=2 et:
