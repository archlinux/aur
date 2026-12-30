# Maintainer: Dimitris Gerasimou <gerasimou.dev at posteo dot net>
pkgname=powerprofile-git
_pkgname=powerprofile
pkgver=r17.7191bd8
pkgrel=1
pkgdesc="Power profiles for MSI laptops from one config file"
arch=(x86_64)
url="https://github.com/dimgerasimou/powerprofile"
license=(GPL-3.0-or-later)
depends=(glibc libx11 libxrandr systemd)
makedepends=(git)
optdepends=(
	'iw: Wi-Fi power saving'
	'jq: refresh rate of the panel on Wayland'
	'msi-ec-dkms-git: performance profile, fans and charge limit'
	'networkmanager: keep Wi-Fi power saving after a reconnect'
	'nvidia-utils: clocks of an NVIDIA graphics card'
	'wlr-randr: refresh rate of the panel on Wayland'
)
options=(!debug)
provides=("$_pkgname")
conflicts=("$_pkgname")
backup=(etc/powerprofile.conf)
source=("$_pkgname::git+$url.git")
sha256sums=(SKIP)

pkgver() {
	cd "$_pkgname"
	printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
	cd "$_pkgname"
	make PREFIX=/usr LIBEXECDIR=/usr/lib X11=1
}

package() {
	cd "$_pkgname"
	make PREFIX=/usr LIBEXECDIR=/usr/lib X11=1 DESTDIR="$pkgdir" install
}
