# Maintainer: Mvkweb <https://github.com/Mvkweb>
# Maintainer: Dan Griffiths <me at evertiro dot com>

_pkgname=zinc
pkgname=zinc-term
pkgver=0.3.0
pkgrel=1
pkgdesc='A terminal emulator written in Zig'
arch=('x86_64' 'aarch64')
url='https://github.com/Mvkweb/zinc'
license=('MIT')
depends=(
	'wayland'
	'libxkbcommon'
	'freetype2'
	'fontconfig'
	'hicolor-icon-theme'
)
# Requires Zig 0.17.x (see build.zig.zon minimum_zig_version).
makedepends=(
	'zig>=0.17'
	'pkgconf'
)
conflicts=('zinc-term-git')
source=("https://github.com/Mvkweb/zinc/releases/download/v$pkgver/zinc-v$pkgver.tar.gz")
sha256sums=('665d1d1d4cb6a96a8e5ccbf2d1b1d9d692e29aabb213992e1497b4f7ac241c03')

build() {
	cd "$srcdir/$_pkgname-v$pkgver"

    # Baseline CPU so the package runs anywhere, not just the build host.
    # Staging prefix: package() copies the tree into $pkgdir.
    zig build \
		-Doptimize=ReleaseSafe \
        -Dcpu=baseline \
        -Dversion="$pkgver" \
        --prefix "$srcdir/stage"
}

package() {
	cd "$srcdir/$_pkgname-v$pkgver"

	cp -a "$srcdir/stage/." "$pkgdir/usr/"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
