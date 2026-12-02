pkgname='wago-app-bin'
pkgver='3.0.2'
pkgrel='1'
pkgdesc='Wago App built from DEB release'
license=('custom:Wago-License')
arch=('x86_64')
depends=(gtk3 libnotify nss libxss libxtst xdg-utils at-spi2-core util-linux-libs libsecret)
optdepends=(libappindicator-gtk3)
source=(WagoApp_3.0.2.deb::https://cdn.wago.io/wagoapp/WagoApp_3.0.2.deb)
sha512sums=('3d1d5613c8bc490bda628e4e127e1dc8cf5e24fe1b8dfc2a1e568239a485106f7efc901aad4f674c19512fd77054282afe3ee09054981b149e3d80a7f3a09f43')

package() {
  echo 'All Rights Reserved The Wago Dev Team <support@wago.io>' >> LICENSE
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  bsdtar -xf "${srcdir}"/data.tar.xz -C "${pkgdir}/"
}
