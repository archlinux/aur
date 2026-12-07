# Maintainer: ensky0 <ensky0 at gmail dot com>
pkgname=tildaz-bin
_pkgname=tildaz
pkgver=0.10.11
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
sha256sums_x86_64=('f4a82db9867da5ef78e0f2428bcf7f80e85dd279caeaac7fc30c517123448e18')
sha256sums_aarch64=('e8bdf1274df8d5b5bdb8fe4fdc7a74d25dc6a10c6c34032c74452952cde8bde2')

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
