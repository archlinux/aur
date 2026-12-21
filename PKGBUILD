# Maintainer: Simone Felici <felicisimone9@gmail.com>

pkgname=quackshell-git
pkgver='r66.4b5f47e'
pkgrel=2
pkgdesc="An ashell-inspired status bar"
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
}

build() {
	cd "$srcdir/quackshell"
	zig build -Doptimize=safe
}

package() {
	cd "$srcdir/quackshell"

	install -Dm755 zig-out/bin/quackshell "$pkgdir/usr/bin/quackshell"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
