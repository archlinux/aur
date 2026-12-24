# Maintainer: TatsuyaM2667 <https://github.com/TatsuyaM2667>
pkgname=ame-browser-git
pkgver=r9.ca95fbd
pkgrel=1
pkgdesc="Terminal web browser with a light reading mode and a Chromium-backed mode, images and video"
arch=('x86_64' 'aarch64')
url="https://github.com/TatsuyaM2667/ame-browser"
license=('GPL-3.0-or-later')
depends=('curl' 'libgcc')
makedepends=('git' 'cargo' 'zig' 'clang')
optdepends=('chromium: real mode, for sites that need JavaScript or a login'
            'ffmpeg: video playback in reading mode'
            'sqlite: import of Firefox bookmarks and history')
provides=('ame-browser')
conflicts=('ame-browser')
options=('!lto' '!debug')
# The Odin compiler is pinned to the release ame is developed with
# (the repo package may lag behind or change std APIs).
_odin=dev-2026-11
source=("git+$url.git")
source_x86_64=("odin-$_odin-x86_64.tar.gz::https://github.com/odin-lang/Odin/releases/download/$_odin/odin-linux-amd64-$_odin.tar.gz")
source_aarch64=("odin-$_odin-aarch64.tar.gz::https://github.com/odin-lang/Odin/releases/download/$_odin/odin-linux-arm64-$_odin.tar.gz")
sha256sums=('SKIP')
sha256sums_x86_64=('65c9f6e97d6f8a30930e151f270ce5aeaa98fe8b2ba49fe067394e2af04f7618')
sha256sums_aarch64=('5bdba22447ea46a99765235e401c2ad83930f967f987aab1531ed76c3aa7ea3b')

pkgver() {
	cd ame-browser
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

_env() {
	local d
	for d in "$srcdir"/odin-linux-*/; do export PATH="${d%/}:$PATH"; break; done
	export RUSTUP_TOOLCHAIN=stable ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-cache"
}

prepare() {
	cd ame-browser
	_env
	# Only what this machine needs: the lock file also names libraries for other systems.
	cargo fetch --locked --target "$(rustc --print host-tuple)" --manifest-path media/Cargo.toml
}

build() {
	cd ame-browser
	_env
	CARGO_NET_OFFLINE=true make
}

check() {
	cd ame-browser
	_env
	CARGO_NET_OFFLINE=true make test
}

package() {
	cd ame-browser
	make install DESTDIR="$pkgdir" PREFIX=/usr
	install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
