# Maintainer: Apostolos Zlatinis <remizlatinis at gmail dot com>

_pkgname=ellinify
pkgname=ellinify-bin
pkgver=0.1.4
pkgrel=1
pkgdesc='Safely install and restore Greek game localizations (prebuilt)'
arch=('x86_64')
url='https://ellinify.remiservices.uk/'
license=('MIT')
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libgcc' 'libsoup3' 'webkit2gtk-4.1')
provides=('ellinify')
conflicts=('ellinify')
source=("${_pkgname}-${pkgver}.deb::https://github.com/RemiZlatinis/ellinify/releases/download/v${pkgver}/Ellinify_${pkgver}_amd64.deb"
        "ellinify-LICENSE::https://raw.githubusercontent.com/RemiZlatinis/ellinify/v${pkgver}/LICENSE"
        "ellinify-1024.png::https://raw.githubusercontent.com/RemiZlatinis/ellinify/v${pkgver}/assets/brand/icon-1024.png")
sha256sums=('5abc2b68fe380c55f89e59733d2f94ff755eb29747e6051033c1db7887332ade'
            '943a22d07dd6d2f92e2af730c3944ecaba938853fb3a983afd43437a83ed6398'
            '4b08a9b20836b01ae5ab5df88d86506141646193ede004e969da83bfdbbc3da1')

prepare() {
  bsdtar -xf "${srcdir}/data.tar.gz" -C "${srcdir}/"
}

package() {
  local icons="${pkgdir}/usr/share/icons/hicolor"
  local src_icons="${srcdir}/usr/share/icons/hicolor"

  cp -a "${srcdir}/usr" "${pkgdir}/"
  install -Dm644 "${srcdir}/ellinify-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  # The 0.1.4 deb bundles exact scale-1 icons (16–512px); add the matching scale-2
  # hicolor dirs so HiDPI lookup gets exact double-resolution files.
  install -Dm644 "${src_icons}/32x32/apps/ellinify-app.png" "${icons}/16x16@2/apps/ellinify-app.png"
  install -Dm644 "${src_icons}/64x64/apps/ellinify-app.png" "${icons}/32x32@2/apps/ellinify-app.png"
  install -Dm644 "${src_icons}/128x128/apps/ellinify-app.png" "${icons}/64x64@2/apps/ellinify-app.png"
  install -Dm644 "${src_icons}/256x256/apps/ellinify-app.png" "${icons}/128x128@2/apps/ellinify-app.png"
  install -Dm644 "${src_icons}/512x512/apps/ellinify-app.png" "${icons}/256x256@2/apps/ellinify-app.png"
  install -Dm644 "${srcdir}/ellinify-1024.png" "${icons}/512x512@2/apps/ellinify-app.png"
}
