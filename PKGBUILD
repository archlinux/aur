# Maintainer: Cabel <mxzcabel at tuta dot com>
# Contributor: metiis <aur at metiis dot com>
# Contributor: Julio Gutierrez <bubuntux at gmail dot com>
# Contributor: Martoko <mbastholm at gmail dot com>

pkgname=nordvpn-bin
pkgver=6.2.0
pkgrel=2
pkgdesc="NordVPN CLI tool for Linux"
arch=('x86_64' 'i686' 'armv7h' 'aarch64' 'armeabi')
url="https://nordvpn.com/download/linux/"
license=('GPL3')
depends=('libxslt')
provides=('nordvpn')
conflicts=('openvpn-nordvpn')
install=nordvpn-bin.install
options=('!strip' '!debug')
source_x86_64=("https://repo.nordvpn.com/deb/nordvpn/debian/pool/main/n/nordvpn/nordvpn_${pkgver//_/-}_amd64.deb")
source_i686=("https://repo.nordvpn.com/deb/nordvpn/debian/pool/main/n/nordvpn/nordvpn_${pkgver//_/-}_i386.deb")
source_armv7h=("https://repo.nordvpn.com/deb/nordvpn/debian/pool/main/n/nordvpn/nordvpn_${pkgver//_/-}_armhf.deb")
source_aarch64=("https://repo.nordvpn.com/deb/nordvpn/debian/pool/main/n/nordvpn/nordvpn_${pkgver//_/-}_arm64.deb")
source_armeabi=("https://repo.nordvpn.com/deb/nordvpn/debian/pool/main/n/nordvpn/nordvpn_${pkgver//_/-}_armel.deb")
sha256sums_x86_64=('5391fdf10fe5fcf4044e12379c9dcea7856585c952841caf69f17a6292bd1899')
sha256sums_i686=('12b020f102f1461c13729e70acc95d48fe790e848d352f35c43f10f26944e9c7')
sha256sums_armv7h=('8c23fad03f85db2082f6121a1e9e051b65dd21f5c4be6fb516452ff507859f8a')
sha256sums_aarch64=('a4846b45923dda5163b82ffc34ba7291604d12e34db5e866d166a9791bcda25b')
sha256sums_armeabi=('d7474d2c27dc479f5ff7c0739ee69ae9e7b367d8e612dd0368f88df42a4fdafb')
_source="${provides}_${pkgver}_*.deb"

package() {
    bsdtar -Oxf ${_source} data.tar.gz | bsdtar -C "${pkgdir}" -xJf -

    mv "${pkgdir}/usr/sbin/nordvpnd" "${pkgdir}/usr/bin"
    rm -r "${pkgdir}/etc/init.d"
    rm -r "${pkgdir}/usr/sbin"
    chmod 750 "${pkgdir}/var/lib/nordvpn/"
    chmod 750 "${pkgdir}/var/lib/nordvpn/data/"
    echo "g nordvpn - -" | install -Dm644 /dev/stdin "${pkgdir}/usr/lib/sysusers.d/${pkgname}.conf"
}
