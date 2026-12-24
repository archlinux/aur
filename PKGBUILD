# Maintainer: agony <27015 at riseup dot net>

pkgname=jsign-bin
pkgver=7.7
pkgrel=1
pkgdesc='Code signing for Windows executables, Microsoft Installers and scripts (prebuilt)'
arch=('any')
url='https://github.com/ebourg/jsign'
license=('Apache-2.0')
depends=('bash' 'java-runtime-headless>=8')
optdepends=('opensc: OPENSC and NITROKEY keystores'
            'pcsclite: PIV, OPENPGP and CRYPTOCERTUM smart cards'
            'yubico-piv-tool: YUBIKEY keystore')
provides=("jsign=${pkgver}")
conflicts=('jsign')
source=("${url}/releases/download/${pkgver}/jsign_${pkgver}_all.deb")
sha256sums=('426eb467c8f39d2acaf82b44cfeae47c674acc171c30666c278087a087a5f232')

package() {
  bsdtar -xf data.tar.gz -C "${pkgdir}"
  ln -sf /usr/share/jsign/jsign.sh "${pkgdir}/usr/bin/jsign"
}
