# Maintainer: marcool04
# Contributor: j.r <j.r@jugendhacker.de>
# Contributor: Matthew Murray <matt@mattmurr.xyz>
pkgname=fprintd-clients-git
pkgver=1.90.1.r3.ga6ec9a2
pkgrel=2
pkgdesc='Fprintd without the daemon (debian/clients-only git branch)'
arch=(x86_64)
license=('GPL-2.0-or-later')
depends=(
  dbus
  dbus-glib
  glib2
  glibc
  libfprint
  libsystemd
  pam
  polkit
)
makedepends=(
  git
  glib2-devel
  meson
  pam_wrapper
  python-cairo
  python-dbus
  python-dbusmock
)
conflicts=(
  fprintd
	fprintd-clients
)
provides=(fprintd-clients)
url="https://gitlab.freedesktop.org/uunicorn/fprintd"
source=(
  "${pkgname}::git+${url}.git#branch=debian/clients-only"
  "0001-disable-systemd-reactivated.diff"
)
sha256sums=('SKIP'
            '05e537a783302f0b01984eee00368deb2bc846bfd16b8892a21aff79c9b7a6ab')

pkgver() {
	cd "$pkgname"
	git describe --long | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$pkgname"
  patch --forward --strip=1 --no-backup-if-mismatch \
        --input="${srcdir}/0001-disable-systemd-reactivated.diff"
}

build() {
	arch-meson "$pkgname" build \
		-D pam_modules_dir=/usr/lib/security
	meson compile -C build
}

check() {
	meson test -C build
}

package() {
	DESTDIR="$pkgdir" meson install -C build
	install -d -m 700 "${pkgdir}/var/lib/fprint"
}
