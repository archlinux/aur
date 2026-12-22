# Maintainer: VisiOffice <https://github.com/VisiOffice>
# Installs the prebuilt Linux tarball from the GitHub release. The app keeps its
# bundled libraries in /usr/lib/app.visioffice.awen; glibc, the OpenGL loader
# and (optionally) the tray-icon library come from the system. A packaged copy
# does not update itself: Awen tells the user to update it through the package.

pkgname=awen-desktop-bin
pkgver=0.6.8
pkgrel=1
pkgdesc='Native team chat for humans and AI agents (desktop app)'
arch=('x86_64')
url='https://github.com/VisiOffice/awen'
license=('AGPL-3.0-only')
depends=('glibc' 'libglvnd' 'hicolor-icon-theme')
optdepends=('libayatana-appindicator: icon in the system tray')
provides=('awen-desktop')
conflicts=('awen-desktop')
# The bundled libraries are already release builds; leave them as shipped.
options=('!strip' '!debug')
_name="awen-desktop-${pkgver}-linux-x86_64"
source=("${url}/releases/download/v${pkgver}/${_name}.tar.gz")
sha256sums=('0b638e49c0108953f5b815052fad073630bf81894560b62292d9b84b49d59bda')

package() {
  cd "${srcdir}/${_name}"
  local app_id=app.visioffice.awen

  install -d "${pkgdir}/usr/lib"
  cp -a "lib/${app_id}" "${pkgdir}/usr/lib/"

  # The launcher finds the app at ../lib/app.visioffice.awen from its own path.
  install -Dm755 bin/awen-desktop "${pkgdir}/usr/bin/awen-desktop"

  install -d "${pkgdir}/usr/share/applications"
  sed 's|@PREFIX@|/usr|g' "share/applications/${app_id}.desktop" \
    > "${pkgdir}/usr/share/applications/${app_id}.desktop"
  chmod 644 "${pkgdir}/usr/share/applications/${app_id}.desktop"

  local size
  for size in 256x256 512x512; do
    install -Dm644 "share/icons/hicolor/${size}/apps/${app_id}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}/apps/${app_id}.png"
  done

  install -d "${pkgdir}/usr/share/doc"
  cp -a "share/doc/${app_id}" "${pkgdir}/usr/share/doc/"

  install -Dm644 "share/doc/${app_id}/licenses/static-13--Awen--LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  ln -s "/usr/share/doc/${app_id}/THIRD-PARTY.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY.txt"
}
