# Maintainer: zacoons <zac@zacoons.com>

pkgname=dnshield-systemd
pkgver=20260724
pkgrel=2
pkgdesc="Systemd script for dnshield."
arch=(any)
url=https://codeberg.org/zacoons/dnshield
license=(Unlicense)
depends=(dnshield-bin)
provides=(dnshield-init)
conflicts=(dnshield-init)
backup=(etc/dnshield.conf)

source=(sysusers conf service)

b2sums=(SKIP SKIP SKIP)

package() {
	cd "$srcdir"
	install -Dm 644 sysusers "$pkgdir/usr/lib/sysusers.d/dnshield.conf"
	install -Dm 644 conf "$pkgdir/etc/dnshield.conf"
	install -Dm 644 service "$pkgdir/usr/lib/systemd/system/dnshield.service"
}
