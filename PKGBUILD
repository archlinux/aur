pkgname="brother-pc-fax"
rawver="2.0.2-3"
pkgver="$(echo ${rawver} | sed y/-/_/)"
pkgrel=1
_revision=1
pkgdesc="utility to send faxes directly from PC using certain Brother printers"
url="https://support.brother.com"
arch=('i686' 'x86_64' 'armv7l')
license=('custom:brother')
install="${pkgname}.install"
depends=('cups' 'lib32-libcups' 'perl')
source=("https://download.brother.com/welcome/dlf105191/brmfcfaxdrv-${rawver}.amd64.deb")
sha256sums=('386ce26f24f8e0b9589e8b622cc55b773aa0f200c24843d6b86b02fc5a13bdd9')

package() {
	cd ${srcdir} || return 1
	ar x brmfcfaxdrv-${rawver}.amd64.deb >/dev/null || return 1
	rm -f brmfcfaxdrv-${rawver}.amd64.deb || return 1
	rm -f debian-binary || return 1
	tar xJf data.tar.xz -C ${pkgdir}
	tar xzf control.tar.gz
	rm control md5sums
	mv postinst prerm postrm ${pkgdir}/opt/brother/fax/brmfcfax
}
