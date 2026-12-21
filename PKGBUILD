_basename='disco-parrot'
pkgname="$_basename-git"
pkgver=0.1.0.r2.f820fb2
pkgrel=1
pkgdesc="Disco Elysium quote on your wayland wallpaper"
arch=('any')
url="https://github.com/arduinocc04/disco-parrot"
license=('MIT')
depends=('layer-shell-qt' 'qt6-base')
makedepends=('git' 'make' 'qt6-base')
provides=("$_basename")
conflicts=("$_basename")
source=("$_basename::git+https://github.com/arduinocc04/disco-parrot.git")
md5sums=('SKIP')

pkgver() {
	cd "$srcdir/$_basename"

	printf "%s" "$(git describe --long | sed 's/\([^-]*-\)g/r\1/;s/-/./g')"
}

prepare() {
	cd "$srcdir/$_basename"

	git submodule update --init --recursive
}

build() {
	cd "$srcdir/$_basename"

	qmake6 -o Makefile disco-parrot.pro
	make
}

package() {
	cd "$srcdir/$_basename"
	mkdir -p "$pkgdir/usr/bin"

	cp disco-parrot "$pkgdir/usr/bin"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$_basename/LICENSE"
}
