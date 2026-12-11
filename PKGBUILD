# Maintainer: ROllerozxa <rollerozxa@voxelmanip.se>
pkgname=sneakernet-git
pkgver=r128.85a14a4
pkgrel=1
pkgdesc='System for securely sending digital messages to other people without using the Internet.'
arch=('any')
url='https://git.sr.ht/~sircmpwn/sneakernet'
license=('EUPL-1.2')
depends=('hare' 'hare-ev' 'hare-message')
makedepends=('git')
provides=('sneakernet')
conflicts=('sneakernet')
source=("git+https://git.sr.ht/~sircmpwn/sneakernet"
		"sneakerd.service")
sha256sums=('SKIP'
            '2f142c7a5f9e7242a79d4be8da8d866e505121f4f5c302ea96d83418b38efc8c')

pkgver() {
	cd "$srcdir/sneakernet"
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
	cd "$srcdir/sneakernet"
	make
}

package() {
	cd "$srcdir/sneakernet"
	make DESTDIR="$pkgdir" PREFIX=/usr install

	install -Dm644 "$srcdir/sneakerd.service" "$pkgdir/usr/lib/systemd/user/sneakerd.service"
}
