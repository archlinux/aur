# Maintainer: Simone Felici <felicisimone9@gmail.com>

pkgname=quackshell-git
pkgver=r0.0000000
pkgrel=1
pkgdesc="A status bar inspired by ashell"
arch=('x86_64' 'aarch64')
url="https://github.com/SimoneFelici/quackshell"
license=('MIT')
depends=('glibc' 'wayland' 'fontconfig')
makedepends=('git' 'zig>=0.17.1' 'pkgconf')
optdepends=('upower: battery module' 'pipewire-pulse: audio module')
provides=('quackshell')
conflicts=('quackshell-bin')
source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
	cd "$srcdir/quackshell"
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
	cd "$srcdir/quackshell"
	ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache" zig build --fetch=all
}

build() {
	cd "$srcdir/quackshell"
	ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache" zig build -Doptimize=safe -Dcpu=baseline
}

package() {
	cd "$srcdir/quackshell"

	install -Dm755 zig-out/bin/quackshell "$pkgdir/usr/bin/quackshell"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
