#!/bin/bash
# Maintainer: ThomasK1966 <admin at thomass-itwiki dot de>
# Contributor: PumpkinCheshire <me at pumpkincheshire dot com>

pkgname=cockpit-navigator
pkgver=0.6.2
pkgrel=1
pkgdesc='A Featureful File Browser for Cockpit.'
url="https://github.com/45Drives/cockpit-navigator"
arch=('any')
license=('GPL-3.0')
depends=('cockpit' 'python' 'rsync' 'zip')
source=("cockpit-navigator-${pkgver}.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
    
b2sums=('032826ec07f9a26239f0aa035d32bb5c4527939a3925e51db8f4ecef616bb79ab0e583b42fd2145602275bed0058a3738ebe212f990c88c9a7620c14e978cff0')

package() {
    cd "$srcdir/$pkgname-$pkgver"
    make DESTDIR="$pkgdir" NAV_VERS=$pkgver install
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
}
