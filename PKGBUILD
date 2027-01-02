# Maintainer: William Varmus <0@willvar.tw>

pkgname=ttf-kerberos-variable
pkgver=1.6.6
pkgrel=1
pkgdesc='Variable serif font family for long-form reading on paper and screens'
arch=('any')
url='https://jul-sh.github.io/Kerberos/'
license=('OFL-1.1-RFN')
conflicts=('ttf-kerberos')
source=(
  "${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/jul-sh/Kerberos/releases/download/v${pkgver}/Kerberos-${pkgver}.zip"
)
sha256sums=('366e494b1939dff3d1b45b6465e961f59c2447dcdd6b8392cdb98bdc45b9fc3c')

package() {
  install -Dm644 "${srcdir}/Kerberos-${pkgver}/variable/"*.ttf \
    -t "${pkgdir}/usr/share/fonts/${pkgname}"
  install -Dm644 "${srcdir}/Kerberos-${pkgver}/OFL.txt" \
    -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
