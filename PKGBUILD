# Contributor: Frank Tang <roadtang@gmail.com>
# Maintainer: Bink

pkgname=hashlink-git
pkgver=1.16.r278.gcfe0800e
pkgrel=1
pkgdesc="A virtual machine for Haxe"
arch=('x86_64' 'aarch64')
url="https://hashlink.haxe.org/"
license=('MIT')
depends=(
	'libgcc'
	'libjpeg-turbo'
	'libpng'
	'libstdc++'
	'libuv'
	'libvorbis'
	'mbedtls'
	'openal'
	'sdl3'
	'sqlite'
	'zlib'
)
makedepends=('git' 'patchelf')
provides=("${pkgname%-git}=${pkgver}")
conflicts=("${pkgname%-git}")
source=('hashlink-git::git+https://github.com/HaxeFoundation/hashlink.git')
sha256sums=('SKIP')

pkgver() {
	git -C "$srcdir/$pkgname" describe --long --tags --exclude latest | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
	# Set prefix to match the install location so the linker bakes the right library path
	make -C "$srcdir/$pkgname" PREFIX=/usr
}

package() {
	make -C "$srcdir/$pkgname" PREFIX="$pkgdir/usr" install

	install -Dm644 "$srcdir/$pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

	# Keep loader search at the default, drop upstream rpath entries
	for _elf in "$pkgdir"/usr/bin/* "$pkgdir"/usr/lib/*.hdll "$pkgdir"/usr/lib/libhl.so; do
		if patchelf --print-rpath "$_elf" >/dev/null 2>&1; then
			patchelf --set-rpath "\$ORIGIN" "$_elf"
		fi
	done
}
