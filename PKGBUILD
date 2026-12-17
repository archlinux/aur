# Contributor: maltzer, loqy
model="mfc-l2900dw"
rawver="4.1.1-0"
shortmodel="$(echo ${model} | sed s/-//g)"
pkgname="brother-${model}"
pkgver="$(echo ${rawver} | sed y/-/_/)"
pkgrel=1
_revision=1
pkgdesc="LPR and CUPS driver for the Brother MFC-L2900DW monochrome laser multifunctional printer"
url="https://support.brother.com/g/b/producttop.aspx?c=us&lang=en&prod=${shortmodel}_us"
arch=('i686' 'x86_64')
license=('custom:brother')
install="${pkgname}.install"
depends=('cups' 'lib32-libcups' 'perl')
optdepends=('brscan5: scanning support' 'brscan-skey: support sending scans to PC directly from printer' 'brother-pc-fax: support sending faxes directly from PC')
source=("https://download.brother.com/welcome/dlf106080/${shortmodel}pdrv-${rawver}.i386.deb")
sha256sums=('76bf9ea3a0793b3bb00cbbf8751890d70933c2de9e09ceb41a2b1adb161e9914')

package() {
	cd ${srcdir} || return 1
	ar x ${shortmodel}pdrv-${rawver}.i386.deb >/dev/null || return 1
	rm -f ${shortmodel}pdrv-${rawver}.i386.deb || return 1
	rm -f debian-binary || return 1
	tar xJf data.tar.xz -C ${pkgdir}
	tar xJf control.tar.xz
	rm control md5sums
	mv postinst prerm postrm ${pkgdir}/opt/brother/Printers/MFCL2900DW
}
