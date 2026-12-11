# Maintainer: ensky0 <ensky0 at gmail dot com>
pkgname=tildaz-bin
_pkgname=tildaz
pkgver=0.11.2
pkgrel=1
pkgdesc='Quake-style drop-down terminal for Wayland, built on libghostty-vt'
arch=('x86_64' 'aarch64')
url='https://github.com/ensky0/tildaz'
license=('AGPL-3.0-or-later')
# Same list as the official packages (dist/linux/package.sh, #865).
depends=('glibc' 'libxkbcommon' 'freetype2' 'fontconfig' 'harfbuzz' 'dbus' 'glib2'
         'libglvnd' 'mesa' 'xdg-utils')
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-linux-aarch64.tar.gz")
sha256sums_x86_64=('0973d5fcf9580f5f54ed44ef0e599492b603b760fa24d23bc2a8d46a25a8c59f')
sha256sums_aarch64=('8d93cccb8274773b3a42c2911b5268c702abfa023bae7356835319521da2415f')

package() {
  cd "${srcdir}/${_pkgname}-v${pkgver}-linux-${CARCH}"

  install -Dm755 tildaz "${pkgdir}/usr/bin/tildaz"

  # The tarball ships a template; fill it the same way the official packages do.
  sed -e 's|__TILDAZ_EXE__|/usr/bin/tildaz|g' \
      -e 's|__TILDAZ_NAME__|TildaZ|g' \
      -e 's|__TILDAZ_ICON__|tildaz|g' \
      -e 's|__TILDAZ_WMCLASS__|tildaz|g' \
      tildaz.desktop > tildaz.desktop.out
  install -Dm644 tildaz.desktop.out "${pkgdir}/usr/share/applications/tildaz.desktop"
  install -Dm644 tildaz.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/tildaz.svg"

  install -d "${pkgdir}/usr/share/tildaz"
  cp -R gnome-extension cinnamon-extension "${pkgdir}/usr/share/tildaz/"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 THIRD-PARTY-NOTICES.md "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES.md"
}
