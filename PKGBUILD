# Maintainer: TatsuyaM2667 <https://github.com/TatsuyaM2667>
pkgname=kagari-git
pkgver=r7.fdf8267
pkgrel=1
pkgdesc="Small, translucent WebKitGTK browser with an icon-only side bar, Firefox add-ons and Firefox Sync (Japanese UI)"
arch=('x86_64' 'aarch64')
url="https://github.com/TatsuyaM2667/kagari"
license=('GPL-3.0-or-later')
depends=('webkitgtk-6.0' 'gtk4' 'glib2' 'glibc' 'libsoup3' 'glib-networking' 'hicolor-icon-theme')
makedepends=('git' 'zig')
checkdepends=('python')
optdepends=('noto-fonts-cjk: Japanese text'
            'gst-plugins-good: video and audio playback'
            'gst-libav: more video and audio formats')
provides=('kagari')
conflicts=('kagari')
options=('!lto' '!debug')
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
	cd kagari
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

_make() {
	export ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-cache"
	make ZIGFLAGS=-mcpu=baseline CFLAGS="$CFLAGS" LDFLAGS="$LDFLAGS" "$@"
}

build() {
	cd kagari
	_make
}

check() {
	cd kagari
	_make test-browser
}

package() {
	cd kagari
	_make install DESTDIR="$pkgdir" PREFIX=/usr
	install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
