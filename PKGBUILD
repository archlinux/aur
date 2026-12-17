# Maintainer: Simon Ser <contact@emersion.fr>

pkgname=hottub-git
_pkgname=hottub
pkgver=r73.8850431
pkgrel=1
pkgdesc='A CI bridge from GitHub to SourceHut'
arch=('x86_64')
url='https://github.com/emersion/hottub'
license=('MIT')
makedepends=('git' 'go')
provides=('hottub')
conflicts=('hottub')
backup=(etc/hottub/params)
source=(
	"git+https://github.com/emersion/hottub.git"
	"hottub.service"
	"hottub.sysusers"
	"hottub.tmpfiles"
	"params"
)
sha256sums=(
	'SKIP'
	'SKIP'
	'SKIP'
	'SKIP'
	'SKIP'
)

pkgver() {
	cd "$srcdir/hottub"
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
	cd "$srcdir/hottub"
	export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
	make PREFIX=/usr
}

package() {
	cd "$srcdir/hottub"
	make PREFIX=/usr DESTDIR=$pkgdir install
	install -Dm644 "$srcdir/params" "$pkgdir/etc/hottub/params"
	install -Dm644 "$srcdir/hottub.sysusers" "$pkgdir/usr/lib/sysusers.d/hottub.conf"
	install -Dm644 "$srcdir/hottub.service" "$pkgdir/usr/lib/systemd/system/hottub.service"
	install -Dm644 "$srcdir/hottub.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/hottub.conf"
}
