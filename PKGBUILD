# Maintainer: zacoons <zac@zacoons.com>

pkgname=dnshield-bin
pkgver=0.2.0
pkgrel=2
pkgdesc="A small, speedy DNS proxy and bad-stuff-blocker."
arch=(x86_64 aarch64 riscv64)
url=https://codeberg.org/zacoons/dnshield
license=(Unlicense)
provides=("dnshield=$pkgver")

source_x86_64=("https://codeberg.org/zacoons/dnshield/releases/download/$pkgver/dnshield-linux-amd64.tar.gz")
source_aarch64=("https://codeberg.org/zacoons/dnshield/releases/download/$pkgver/dnshield-linux-aarch64.tar.gz")
source_riscv64=("https://codeberg.org/zacoons/dnshield/releases/download/$pkgver/dnshield-linux-riscv64.tar.gz")

b2sums_x86_64=(SKIP)
b2sums_aarch64=(SKIP)
b2sums_riscv64=(SKIP)

package() {
	cd "$srcdir"
	install -Dm 755 dnshield "$pkgdir/usr/bin/dnshield"
}
