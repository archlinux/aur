# Maintainer: Apostolos Zlatinis <remizlatinis at gmail dot com>

_pkgname=ellinify
pkgname=ellinify-bin
pkgver=0.1.3
pkgrel=1
pkgdesc='Safely install and restore Greek game localizations (prebuilt)'
arch=('x86_64')
url='https://ellinify.remiservices.uk/'
license=('MIT')
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libgcc' 'libsoup3' 'webkit2gtk-4.1')
provides=('ellinify')
conflicts=('ellinify')
source=("${_pkgname}-${pkgver}.deb::https://github.com/RemiZlatinis/ellinify/releases/download/v${pkgver}/Ellinify_${pkgver}_amd64.deb"
        "ellinify-LICENSE::https://raw.githubusercontent.com/RemiZlatinis/ellinify/v${pkgver}/LICENSE")
sha256sums=('5c9abcedeaf041d025a44cffbf020f829b5042540bb773e6aa1196be5ee496ce'
            '943a22d07dd6d2f92e2af730c3944ecaba938853fb3a983afd43437a83ed6398')

prepare() {
  bsdtar -xf "${srcdir}/data.tar.gz" -C "${srcdir}/"
}

package() {
  cp -a "${srcdir}/usr" "${pkgdir}/"
  install -Dm644 "${srcdir}/ellinify-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
