# Maintainer: raindropqwq <raindropqwq@outlook.com>

pkgname=foliole-bin
pkgver=0.9.0
pkgrel=1
pkgdesc="An approachable incremental reading app"
arch=('x86_64')
url="https://foliole.app/"
license=('AGPL-3.0-only')
depends=('gtk3' 'libnotify' 'nss' 'libxss' 'libxtst' 'xdg-utils' 'at-spi2-core'
  'util-linux-libs' 'libsecret' 'avahi' 'hicolor-icon-theme' 'alsa-lib'
  'libcups' 'dbus' 'libx11' 'mesa')
provides=('foliole')
conflicts=('foliole')
options=('!strip')
noextract=("Foliole-Linux-Experimental-amd64-${pkgver}.deb")
source=("https://github.com/campfirium/foliole/releases/download/v${pkgver}/Foliole-Linux-Experimental-amd64-${pkgver}.deb")
sha256sums=('ba415f112822ec9673c4d0e010e82088b201222986833b9f511e8b96dfd1cfd3')

package() {
  cd "${srcdir}"

  bsdtar -xf "Foliole-Linux-Experimental-amd64-${pkgver}.deb" data.tar.xz
  bsdtar -xf data.tar.xz -C "${pkgdir}" --exclude='./usr/share/doc/*'

  install -Dm644 \
    "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/foliole.png" \
    "${pkgdir}/usr/share/icons/hicolor/512x512/apps/foliole.png"

  install -d "${pkgdir}/usr/bin"
  ln -s /opt/Foliole/bin/foliole "${pkgdir}/usr/bin/foliole"

  install -Dm644 "${pkgdir}/opt/Foliole/resources/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
