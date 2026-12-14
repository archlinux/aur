# Maintainer: William Varmus <0@willvar.tw>

pkgname=ttf-kerberos-variable
pkgver=1.5.0
pkgrel=2
pkgdesc='Variable serif font family for long-form reading on paper and screens'
arch=('any')
url='https://jul-sh.github.io/Kerberos/'
license=('OFL-1.1-RFN')
conflicts=('ttf-kerberos')
source=(
  "${pkgname}-${pkgver}-${pkgrel}.zip::https://github.com/jul-sh/Kerberos/releases/download/v${pkgver}/Kerberos-${pkgver}.zip"
)
sha256sums=('4e7f31ea9e7f6b98b7f233f158cd793c5b1f93f13b3ca57c91f8167b229d2929')

package() {
  install -Dm644 "${srcdir}/Kerberos-${pkgver}/variable/"*.ttf \
    -t "${pkgdir}/usr/share/fonts/${pkgname}"
  install -Dm644 "${srcdir}/Kerberos-${pkgver}/OFL.txt" \
    -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
