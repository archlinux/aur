# Maintainer: atvknox <atvknox at gmail dot com>
# Contributor: Valerie F. <valefox@disroot.org>	

pkgname="lui-file-manager-git"
_pkgname="lui-file-manager"
pkgver=r251.e12d292
pkgrel=1
pkgdesc="A lightweight TUI file manager with an ls-style interface"
arch=("x86_64")
url="https://codeberg.org/lukeflo/lui"
license=('GPL-3.0-or-later')
depends=('glibc')
makedepends=('git' "zig")
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("$_pkgname::git+https://codeberg.org/lukeflo/lui")
sha256sums=('SKIP')

pkgver() {
	cd "$_pkgname"
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
	cd "$_pkgname"
    export ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache"
    zig build --fetch
}

build() {
	cd "$_pkgname"
    export ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache"
    zig build -Doptimize=ReleaseFast
}

package() {
	cd "$_pkgname"
    export ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache"
	DESTDIR="$pkgdir" zig build --prefix /usr -Doptimize=ReleaseFast
}
