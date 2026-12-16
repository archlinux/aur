# Maintainer: Frestein <fresteinart@gmail.com>

pkgname=lem-sdl3-nightly
pkgver=nightly.latest.r0.g96b8faa57
pkgrel=8
pkgdesc="Common Lisp editor/IDE with SDL3 frontend (nightly build)"
arch=('x86_64')
url="https://github.com/lem-project/lem"
license=('MIT')
depends=('sbcl' 'sdl3' 'sdl3_image' 'sdl3_ttf' 'enchant' 'tree-sitter' 'libvterm')
makedepends=('git' 'qlot')
optdepends=('fd: for fuzzy file search')
conflicts=('lem' 'lem-nightly' 'lem-webview' 'lem-webview-nightly' 'lem-sdl2')
options=('!strip')
source=("${pkgname}::git+https://github.com/lem-project/lem.git#tag=nightly-latest"
	"terminal-runtime-path.patch"
	"sdl-resource-path.patch")
sha256sums=('SKIP'
	'2683ee180da9f5f4a569b25a8a5161bc526f14d2f5d98dbf854efc93a379f972'
	'0703a64e8b36498eed7c2c8c6bed3b9c0f27b91fe2efdbec861a707a962962db')

pkgver() {
	cd "${pkgname}"
	git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	cd "${pkgname}"
	patch -Np1 -i "$srcdir/terminal-runtime-path.patch"
	patch -Np1 -i "$srcdir/sdl-resource-path.patch"
}

build() {
	cd "${pkgname}"
	sed -i 's|^(sb-ext:save-lisp-and-die|(setf cffi:*foreign-library-directories* (list #p"/usr/lib/lem/"))\n\n(sb-ext:save-lisp-and-die|' scripts/build-*.lisp
	grep -Fq '(setf cffi:*foreign-library-directories* (list #p"/usr/lib/lem/"))' scripts/build-*.lisp || return 1
	make sdl3
	ts_wrapper=$(find -L .qlot -path '*/tree-sitter-cl-*/c-wrapper/ts-wrapper.c' -print -quit)
	cc -shared -fPIC -o libts-wrapper.so "$ts_wrapper" -ltree-sitter
}

check() {
	cd "${pkgname}"
	local status=0
	test -d extensions/terminal/lib
	test -f frontends/sdl3/resources/fonts/NotoSansMono-Regular.ttf
	mv extensions/terminal/lib extensions/terminal/lib.hidden
	timeout 10 ./lem --version || status=$?
	LEM_RESOURCE_DIRECTORY="$PWD/frontends/sdl3/" \
		SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy SDL_RENDER_DRIVER=software \
		timeout 20 ./lem -i sdl3 -q --eval '(lem:exit-lem)' || status=$?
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
	install -d "$pkgdir/usr/share/lem"
	cp -a frontends/sdl3/resources "$pkgdir/usr/share/lem/"
	install -Dm644 scripts/install/lem-sdl3.desktop \
		"${pkgdir}/usr/share/applications/lem-sdl3-nightly.desktop"
	sed -i 's|/usr/local/bin/lem|/usr/bin/lem|' \
		"${pkgdir}/usr/share/applications/lem-sdl3-nightly.desktop"
	install -Dm644 scripts/install/lem.svg \
		"${pkgdir}/usr/share/icons/hicolor/scalable/apps/lem.svg"
}

# vim:set ts=2 sw=2 et:
