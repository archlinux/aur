# Maintainer: Cabel <mxzcabel at tuta dot com>
# Contributor: metiis <aur at metiis dot com>
# Contributor: Julio Gutierrez <bubuntux at gmail dot com>
# Contributor: Martoko <mbastholm at gmail dot com>

pkgname=nordvpn-bin
pkgver=6.2.1
pkgrel=1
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
sha256sums_x86_64=('9d9068f3c83d839597b724b6b93359f0ae06e75df600f1cd601c2fe028cb173e')
sha256sums_i686=('a4b5978993e5d8ba41a1ed4dc4897e8a9ad1b4632c260d7b4b4b4e14c09eb6ec')
sha256sums_armv7h=('3d8461530f9b0ef7dc65795a6d1b07ecfe2383f54177a8368b242e0a8f7b2147')
sha256sums_aarch64=('901ae348cc4260701838d445f872647efa6289a6521605e9075a0f78f8e1f5a4')
sha256sums_armeabi=('c22dc0860db589369b9fa0a2a5718d6d766c086bcb52f47577933731ed8bc4e3')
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
