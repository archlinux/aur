# Maintainer: Eugene Flanagin <eflanagin at pm dot me>
# amdgpu-i2c-guard is Copyright (C) 2026 by Eugene Flanagin. Licensed under GPL-3.0-or-later.
pkgname=amdgpu-i2c-guard
pkgver=0.1.0
pkgrel=1
pkgdesc='Make unsafe AMD GPU i2c buses root-only; keep HDMI/DVI DDC and DP aux usable'
arch=(any)
url='https://github.com/eugenesflanagin-spec/amdgpu-i2c-guard'
license=(GPL-3.0-or-later)
depends=(sh acl systemd)
install=amdgpu-i2c-guard.install
source=("$pkgname-$pkgver.tar.gz::https://github.com/eugenesflanagin-spec/amdgpu-i2c-guard/archive/v$pkgver.tar.gz")
# SKIP only until the v$pkgver tag exists; the real sha256 is filled in at release time.
sha256sums=('39c85160baddc4993b8b2785b4abfe7a84f81a948a511a14c61b1ea64111e421')

check() {
	cd "$pkgname-$pkgver"
	make check
}

package() {
	cd "$pkgname-$pkgver"
	make DESTDIR="$pkgdir" PREFIX=/usr install
}
