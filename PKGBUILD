# Maintainer: Runnytu < runnytu at gmail dot com >
# OldMaintainer: Alexey Kharlamov <der@2-47.ru>
# Contributor: David Dufberg Tøttrup <david at dufberg dot se>
# Contributor: Jordi De Groof <jordi(dot)degroof(at)gmail(dot)com>
# Contributor: pyther <pyther@pyther.net>
# Contributor: z3ntu <WEI16416@spengergasse.at>

pkgname=packettracer
pkgver=9.2.0
pkgrel=1
pkgdesc="A cross-platform visual simulation tool designed by Cisco Systems that allows users to create network topologies and imitate modern computer network"
arch=( 'x86_64' )
depends=('fuse2')
options=('!strip' '!emptydirs')
url="https://www.netacad.com/resources/lab-downloads"
license=('LicenseRef-Cisco-EULA')

source=('local://CiscoPacketTracer_920_Ubuntu_64bit.deb')
sha512sums=('4a6330bd1a150de483f2a666b83d0fc4d7c4ab3ecc4df2eaa0906e6b95f2c05e95ca90e1cad03da823df8562111244a85a751c1bbab7471fdaa92ab6b7c318b5')

package() {

	tar xf data.tar.xz -C "${pkgdir}"
	chown -R 0:0 "${pkgdir}"
	mkdir -p "${pkgdir}/usr/lib/"
	mv "${pkgdir}/opt/pt/" "${pkgdir}/usr/lib/packettracer/"

}
