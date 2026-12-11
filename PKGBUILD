# Maintainer: Roshless <pkg@roshless.com>

pkgname=pixdump
pkgver=1.0
pkgrel=1
pkgdesc="CLI client for the pixdump screenshot upload thingy"
url="https://git.roshless.me/infra/pixdump"
arch=('x86_64' 'i686')
license=('GPL3')
makedepends=('go')
source=("https://git.roshless.me/infra/$pkgname/archive/$pkgver.tar.gz")
sha512sums=('4fefae8cb583abaf51e1f73fb7cc7b5be19fab2d71b02faa4b313ffc5644153e26beb2251920f2a0bb76c80176c7e13660f8884694c904d3b100b064b0a1bd21')

build() {
	cd $pkgname

	go build \
	    -trimpath \
	    -buildmode=pie \
	    -mod=readonly \
	    -modcacherw \
	    -ldflags "-linkmode external -extldflags \"${LDFLAGS}\"" \
	    -o $pkgname \
	    ./cmd/$pkgname
}

package() {
	cd $pkgname
	install -Dm755 $pkgname -t "$pkgdir/usr/bin/"
}
