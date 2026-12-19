# Maintainer: nVjhNFGQWoBQEthk

_pkgname=ducksforducks
pkgname=$_pkgname-git
pkgver=r10.35a11da
pkgrel=2
pkgdesc='Ducks for Ducks is a simple proxy service to geeksforgeeks.org'
url='https://git.private.coffee/PrivateCoffee/ducksforducks'
arch=('any')
makedepends=('git')
depends=('gunicorn' 'python-flask' 'python-beautifulsoup4')
provides=($_pkgname)
conflicts=($_pkgname)
source=(
	"$_pkgname::git+$url"
	"ducksforducks.service"
	"ducksforducks.sysusers"
	"patch"
)
sha256sums=('SKIP' 'SKIP' 'SKIP' 'SKIP')

pkgver() {
	cd "$srcdir/$_pkgname"
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
	cd "$srcdir/$_pkgname"
	git apply "$srcdir/patch"
}

package() {
	cd "$srcdir/$_pkgname"

	install -Dm644 src/ducksforducks/app.py "$pkgdir/usr/share/$pkgname/app.py"
	cp -r "src/ducksforducks/static" "$pkgdir/usr/share/$pkgname/static"
	cp -r "src/ducksforducks/templates" "$pkgdir/usr/share/$pkgname/templates"

	install -Dm644 "$srcdir/ducksforducks.service" "$pkgdir/usr/lib/systemd/system/ducksforducks.service"
	install -Dm644 "$srcdir/ducksforducks.sysusers" "$pkgdir/usr/lib/sysusers.d/ducksforducks.conf"
}
