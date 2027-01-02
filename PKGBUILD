# Maintainer: DreamMaoMao <maoopzopaasnmakslpo@gmail.com>

pkgname=mprop
pkgver=r1.bb967a1
pkgrel=1
epoch=1
pkgdesc='Interactive client inspector for the Mango Wayland compositor'
arch=('any')
url='https://github.com/mangowm/mprop'
license=('MIT')
depends=('jq' 'slurp')
makedepends=('git')
source=("$pkgname::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
	cd "$srcdir/$pkgname"
	printf 'r%s.%s' "$(git rev-list --count HEAD)" \
		"$(git rev-parse --short HEAD)"
}

package() {
	cd "$srcdir/$pkgname"
	install -Dm755 mprop "$pkgdir/usr/bin/mprop"
}
