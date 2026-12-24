# Maintainer: TatsuyaM2667 <https://github.com/TatsuyaM2667>
pkgname=seoritsu-git
pkgver=r18.30c59ff
pkgrel=1
pkgdesc="Translucent code editor in pure Odin on Wayland: uses Zed's settings, extensions and language servers"
arch=('x86_64' 'aarch64')
url="https://github.com/TatsuyaM2667/seoritsu"
license=('GPL-3.0-or-later')
depends=('wayland' 'libxkbcommon' 'freetype2' 'fontconfig' 'hicolor-icon-theme' 'noto-fonts-cjk' 'ttf-nerd-fonts-symbols')
makedepends=('git' 'zig' 'clang')
checkdepends=('ripgrep')
optdepends=('zed: language servers, extensions and themes to use'
            'ripgrep: search and replace in the whole project'
            'git: change marks, git panel, blame'
            'kuraokami-git: default terminal'
            'librsvg: SVG preview'
            'python: debugging Python programs'
            'gdb: debugging C, C++, Rust, Zig and Odin programs'
            'lldb: debugging them without gdb'
            'github-cli: GitHub login, creating and cloning repositories'
            'nodejs: GitHub Copilot, Prettier, language servers written in JavaScript'
            'npm: installing them from the editor'
            'claude-code: AI panel'
            'opencode: AI panel'
            'adwaita-fonts: interface font')
provides=('seoritsu')
conflicts=('seoritsu')
# The Odin compiler is pinned to the release seoritsu is developed with
# (the repo package may lag behind or change std APIs).
_odin=dev-2026-11
source=("git+https://github.com/TatsuyaM2667/seoritsu.git")
source_x86_64=("odin-$_odin-x86_64.tar.gz::https://github.com/odin-lang/Odin/releases/download/$_odin/odin-linux-amd64-$_odin.tar.gz")
source_aarch64=("odin-$_odin-aarch64.tar.gz::https://github.com/odin-lang/Odin/releases/download/$_odin/odin-linux-arm64-$_odin.tar.gz")
sha256sums=('SKIP')
sha256sums_x86_64=('65c9f6e97d6f8a30930e151f270ce5aeaa98fe8b2ba49fe067394e2af04f7618')
sha256sums_aarch64=('5bdba22447ea46a99765235e401c2ad83930f967f987aab1531ed76c3aa7ea3b')

pkgver() {
	cd seoritsu
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

_odin_bin() {
	echo "$srcdir"/odin-linux-*/odin
}

build() {
	cd seoritsu
	export ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-cache"
	ODIN="$(_odin_bin)" ./build.sh
}

check() {
	cd seoritsu
	"$(_odin_bin)" test src -define:ODIN_TEST_THREADS=1
}

package() {
	cd seoritsu
	install -Dm755 seoritsu "$pkgdir/usr/bin/seoritsu"
	install -Dm644 packaging/seoritsu.desktop "$pkgdir/usr/share/applications/seoritsu.desktop"
	install -Dm644 assets/seoritsu.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/seoritsu.svg"
	install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
	install -Dm644 third_party/tree-sitter/LICENSE "$pkgdir/usr/share/licenses/$pkgname/tree-sitter-LICENSE"
	install -Dm644 third_party/tree-sitter/src/unicode/LICENSE "$pkgdir/usr/share/licenses/$pkgname/unicode-LICENSE"
}
