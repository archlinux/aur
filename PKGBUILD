# Maintainer: Apostolos Zlatinis <remizlatinis at gmail dot com>

_pkgname=ellinify
pkgname=ellinify-bin
pkgver=0.1.3
pkgrel=2
pkgdesc='Safely install and restore Greek game localizations (prebuilt)'
arch=('x86_64')
url='https://ellinify.remiservices.uk/'
license=('MIT')
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libgcc' 'libsoup3' 'webkit2gtk-4.1')
provides=('ellinify')
conflicts=('ellinify')
source=("${_pkgname}-${pkgver}.deb::https://github.com/RemiZlatinis/ellinify/releases/download/v${pkgver}/Ellinify_${pkgver}_amd64.deb"
        "ellinify-LICENSE::https://raw.githubusercontent.com/RemiZlatinis/ellinify/v${pkgver}/LICENSE"
        "ellinify-64.png::https://raw.githubusercontent.com/RemiZlatinis/ellinify/v${pkgver}/src-tauri/icons/64x64.png"
        "ellinify-1024.png::https://raw.githubusercontent.com/RemiZlatinis/ellinify/v${pkgver}/assets/brand/icon-1024.png")
sha256sums=('5c9abcedeaf041d025a44cffbf020f829b5042540bb773e6aa1196be5ee496ce'
            '943a22d07dd6d2f92e2af730c3944ecaba938853fb3a983afd43437a83ed6398'
            '3e590afb3d16655b5982e0de89f10add5b36bfe6d0421a1ce39325a78947f8f2'
            '4b08a9b20836b01ae5ab5df88d86506141646193ede004e969da83bfdbbc3da1')

prepare() {
  bsdtar -xf "${srcdir}/data.tar.gz" -C "${srcdir}/"
}

package() {
  local icons="${pkgdir}/usr/share/icons/hicolor"
  local src_icons="${srcdir}/usr/share/icons/hicolor"

  cp -a "${srcdir}/usr" "${pkgdir}/"
  install -Dm644 "${srcdir}/ellinify-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  # Tauri 2.13 puts 128x128@2x (256px) under 256x256@2 and omits 128x128@2/256x256;
  # install a spec-correct hicolor set (scale-2 dirs hold double-resolution pixels).
  install -Dm644 "${src_icons}/32x32/apps/ellinify-app.png" "${icons}/32x32/apps/ellinify-app.png"
  install -Dm644 "${src_icons}/32x32/apps/ellinify-app.png" "${icons}/16x16@2/apps/ellinify-app.png"
  install -Dm644 "${srcdir}/ellinify-64.png" "${icons}/64x64/apps/ellinify-app.png"
  install -Dm644 "${srcdir}/ellinify-64.png" "${icons}/32x32@2/apps/ellinify-app.png"
  install -Dm644 "${src_icons}/128x128/apps/ellinify-app.png" "${icons}/128x128/apps/ellinify-app.png"
  install -Dm644 "${src_icons}/128x128/apps/ellinify-app.png" "${icons}/64x64@2/apps/ellinify-app.png"
  install -Dm644 "${src_icons}/256x256@2/apps/ellinify-app.png" "${icons}/256x256/apps/ellinify-app.png"
  install -Dm644 "${src_icons}/256x256@2/apps/ellinify-app.png" "${icons}/128x128@2/apps/ellinify-app.png"
  install -Dm644 "${src_icons}/512x512/apps/ellinify-app.png" "${icons}/512x512/apps/ellinify-app.png"
  install -Dm644 "${src_icons}/512x512/apps/ellinify-app.png" "${icons}/256x256@2/apps/ellinify-app.png"
  install -Dm644 "${srcdir}/ellinify-1024.png" "${icons}/512x512@2/apps/ellinify-app.png"
}
