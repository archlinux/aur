#!/bin/bash
# Maintainer: Sergey Shatunov <me@aur.rocks>

pkgname=cockpit-sensors
pkgver=2.4.1
pkgrel=1
pkgdesc='Module for Cockpit that displays all data reported by lm-sensors'
url="https://github.com/ocristopfer/cockpit-sensors"
arch=('x86_64')
license=('GPL-2.0' 'LGPL-2.1')
depends=('cockpit' 'lm_sensors')
makedepends=('nodejs' 'npm' 'gettext' 'git')
source=("git+https://github.com/ocristopfer/cockpit-sensors.git#tag=$pkgver")
b2sums=('b49097c150e88eca1a2b847e6dbdb4276cdc17a9767e9e6e9f7f329cca514a5f19e4be53acd4db04600379f660f86b710efcd5d5b2bcfffbf1088261d93c47a3')

_make() {
	make VERSION="$pkgver" PREFIX=/usr "$@"
}

build() {
    cd "$srcdir/$pkgname"
    _make
}

package() {
    cd "$srcdir/$pkgname"
    _make DESTDIR="$pkgdir" install
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
}
