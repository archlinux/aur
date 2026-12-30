# Maintainer: Dimitris Gerasimou <gerasimou.dev at posteo dot net>
pkgname=msiecctl-git
_pkgname=msiecctl
pkgver=r2.9c60f6d
pkgrel=1
pkgdesc="Settings of MSI laptops: performance profile, fans, charge limit, LEDs"
arch=(x86_64)
url="https://github.com/dimgerasimou/msiecctl"
license=(GPL-3.0-or-later)
depends=(dbus glibc systemd)
makedepends=(git)
optdepends=('msi-ec-dkms-git: the driver, for laptops the one in the kernel lacks')
options=(!debug)
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("$_pkgname::git+$url.git")
sha256sums=(SKIP)

pkgver() {
	cd "$_pkgname"
	printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
	cd "$_pkgname"
	make PREFIX=/usr LIBEXECDIR=/usr/lib/msiecctl DBUSPOLICYDIR=/usr/share/dbus-1/system.d
}

package() {
	cd "$_pkgname"
	make PREFIX=/usr LIBEXECDIR=/usr/lib/msiecctl DBUSPOLICYDIR=/usr/share/dbus-1/system.d DESTDIR="$pkgdir" install
}
