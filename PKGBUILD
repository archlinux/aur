# Maintainer: TatsuyaM2667 <https://github.com/TatsuyaM2667>
pkgname=kuraokami-git
pkgver=r132.c91e256
pkgrel=1
pkgdesc="Tiny, fast, power-friendly, animation-focused GPU terminal emulator written in Odin"
arch=('x86_64' 'aarch64')
url="https://github.com/TatsuyaM2667/kuraokami"
license=('GPL-3.0-or-later')
depends=('sdl3' 'freetype2' 'fontconfig' 'hicolor-icon-theme')
makedepends=('git' 'zig' 'clang')
optdepends=('zsh: built-in shell integration and preset (recommended)'
            'fastfetch: system info in the first tab'
            'libnotify: desktop notifications (OSC 9/777, finished commands)'
            'xdg-utils: open links with Ctrl+click'
            'sqlite: opencode, Codex and Antigravity data in the agent panel')
provides=('kuraokami')
conflicts=('kuraokami')
# The Odin compiler is pinned to the release kuraokami is developed with
# (the repo package may lag behind or change std APIs).
_odin=dev-2026-11
source=("git+https://github.com/TatsuyaM2667/kuraokami.git")
source_x86_64=("odin-$_odin-x86_64.tar.gz::https://github.com/odin-lang/Odin/releases/download/$_odin/odin-linux-amd64-$_odin.tar.gz")
source_aarch64=("odin-$_odin-aarch64.tar.gz::https://github.com/odin-lang/Odin/releases/download/$_odin/odin-linux-arm64-$_odin.tar.gz")
sha256sums=('SKIP')
sha256sums_x86_64=('65c9f6e97d6f8a30930e151f270ce5aeaa98fe8b2ba49fe067394e2af04f7618')
sha256sums_aarch64=('5bdba22447ea46a99765235e401c2ad83930f967f987aab1531ed76c3aa7ea3b')

pkgver() {
	cd kuraokami
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

_odin_path() {
	for d in "$srcdir"/odin-linux-*/; do printf '%s' "${d%/}"; return; done
}

build() {
	cd kuraokami
	PATH="$(_odin_path):$PATH" ./build.sh
}

check() {
	cd kuraokami
	PATH="$(_odin_path):$PATH" odin test src -extra-linker-flags:"-L$PWD/lib" -define:ODIN_TEST_THREADS=1 \
		-define:COMPRESS_OUTPUT_ALLOCATE_MAX=268435456
}

package() {
	cd kuraokami
	DESTDIR="$pkgdir" PREFIX=/usr ./install.sh
	install -Dm644 third_party/kbts/src/LICENSE "$pkgdir/usr/share/licenses/$pkgname/kb_text_shape-LICENSE"
	install -Dm644 third_party/kbts/LICENSE-odin-bindings "$pkgdir/usr/share/licenses/$pkgname/odin-bindings-LICENSE"
}
