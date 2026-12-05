# Maintainer: Klimenko Maxim <klimenkomaximsergievich@gmail.com>
# Contributor: Alexander De Sousa <archaur.xandy21@spamgourmet.com>

pkgname=udev-notify-bzr
pkgver=42
pkgrel=3
pkgdesc="Visual hardware notifications for Linux. (Bazaar version)"
arch=('i686' 'x86_64')
url="https://launchpad.net/udev-notify"
license=('GPL3')
depends=('libnotify' 'udev' 'python-notify2' 'python-pyudev')
makedepends=('git')
source=('git+https://github.com/asciiscry3r/udev-notify-bzr.git')
sha1sums=('SKIP')
conflicts=('udev-notify-bzr')
provides=('udev-notify-bzr')

package() {
	cd "${pkgname}"
	make DESTDIR="${pkgdir}"
}
