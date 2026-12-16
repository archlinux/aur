# Maintainer: Frestein <fresteinart@gmail.com>

pkgname=lem-sdl2
pkgver=2.3.0
pkgrel=8
pkgdesc='Common Lisp editor/IDE with SDL2 frontend'
arch=('x86_64')
url='https://github.com/lem-project/lem'
license=('MIT')
depends=('sbcl' 'sdl2-compat' 'sdl2_image' 'sdl2_ttf')
makedepends=('git' 'qlot')
optdepends=('fd: for fuzzy file search')
conflicts=('lem' 'lem-nightly' 'lem-webview' 'lem-webview-nightly' 'lem-sdl3-nightly')
options=('!strip')
source=("${pkgname}-${pkgver}::git+https://github.com/lem-project/lem.git#tag=v${pkgver}"
	"terminal-runtime-path.patch"
	"sdl-resource-path.patch")
sha256sums=('a59fe4b3f9f214b7e8e308649a60f94b4acbde695f2aaa73fbb0444ce67b89b1'
	'2683ee180da9f5f4a569b25a8a5161bc526f14d2f5d98dbf854efc93a379f972'
	'd606b5736c9c901a568826722ef5bf5e63360da71e3959fe30c858551aa9ab00')

prepare() {
	cd "${pkgname}-${pkgver}"
	patch -Np1 -i "$srcdir/terminal-runtime-path.patch"
	patch -Np1 -i "$srcdir/sdl-resource-path.patch"
}

build() {
	cd "${pkgname}-${pkgver}"
	sed -i 's|^(sb-ext:save-lisp-and-die|(setf cffi:*foreign-library-directories* (list #p"/usr/lib/lem/"))\n\n(sb-ext:save-lisp-and-die|' scripts/build-*.lisp
	grep -Fq '(setf cffi:*foreign-library-directories* (list #p"/usr/lib/lem/"))' scripts/build-*.lisp || return 1
	make sdl2
}

check() {
	cd "${pkgname}-${pkgver}"
	local status=0
	test -d extensions/terminal/lib
	test -f frontends/sdl2/resources/fonts/NotoSansMono-Regular.ttf
	mv extensions/terminal/lib extensions/terminal/lib.hidden
	timeout 10 ./lem --version || status=$?
	LEM_RESOURCE_DIRECTORY="$PWD/frontends/sdl2/" \
		SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy SDL_RENDER_DRIVER=software \
		timeout 20 ./lem -i sdl2 -q --eval '(lem:exit-lem)' || status=$?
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
	install -d "$pkgdir/usr/share/lem"
	cp -a frontends/sdl2/resources "$pkgdir/usr/share/lem/"
	install -Dm644 scripts/install/lem-sdl2.desktop \
		"${pkgdir}/usr/share/applications/lem-sdl2.desktop"
	sed -i 's|/usr/local/bin/lem|/usr/bin/lem|' \
		"${pkgdir}/usr/share/applications/lem-sdl2.desktop"
	install -Dm644 scripts/install/lem.svg \
		"${pkgdir}/usr/share/icons/hicolor/scalable/apps/lem.svg"
}

# vim:set ts=2 sw=2 et:
