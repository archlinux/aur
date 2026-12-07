# Maintainer: zacoons <zac@zacoons.com>

pkgname=dnshield-openrc
pkgver=20260724
pkgrel=1
pkgdesc="OpenRC script for dnshield."
arch=(any)
url=https://codeberg.org/zacoons/dnshield
license=(Unlicense)
depends=(dnshield)
backup=(etc/dnshield.conf)

source=(sysusers conf service)

b2sums=(SKIP SKIP SKIP)

package() {
	cd "$srcdir"
	install -Dm 644 sysusers "$pkgdir/usr/lib/sysusers.d/dnshield.conf"
	install -Dm 644 conf "$pkgdir/etc/dnshield.conf"
	install -Dm 755 service "$pkgdir/etc/init.d/dnshield"
}
