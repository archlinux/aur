# Maintainer: Simon Ser <contact@emersion.fr>

pkgname=pushgarden-git
_pkgname=pushgarden
pkgver=r54.5bddced
pkgrel=1
pkgdesc='A Web Push gateway to proprietary services'
arch=('x86_64')
url='https://codeberg.org/emersion/pushgarden'
license=('AGPLv3')
makedepends=('git' 'go')
provides=('pushgarden')
conflicts=('pushgarden')
backup=(etc/pushgarden/params)
source=(
	"git+https://codeberg.org/emersion/pushgarden.git"
	"pushgarden.service"
	"pushgarden.sysusers"
	"pushgarden.tmpfiles"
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
	cd "$srcdir/pushgarden"
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
	cd "$srcdir/pushgarden"
	export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
	go build .
}

package() {
	cd "$srcdir/pushgarden"
	install -D pushgarden "$pkgdir/usr/bin/pushgarden"
	install -Dm644 "$srcdir/params" "$pkgdir/etc/pushgarden/params"
	install -Dm644 "$srcdir/pushgarden.sysusers" "$pkgdir/usr/lib/sysusers.d/pushgarden.conf"
	install -Dm644 "$srcdir/pushgarden.service" "$pkgdir/usr/lib/systemd/system/pushgarden.service"
	install -Dm644 "$srcdir/pushgarden.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/pushgarden.conf"
}
