# Maintainer: Richard Fleming <rfleming@acqusys.com>
# The release workflow fills in pkgver and both checksums from the promoted packages.
pkgname=taskeract
pkgver=3.0.0
pkgrel=1
pkgdesc="Desktop app for orchestrating AI coding agents"
arch=('x86_64' 'aarch64')
url="https://f001.backblazeb2.com/file/taskeract-pub/releases"
license=('LicenseRef-Taskeract_EULA')
depends=(
  'gtk3'
  'nss'
  'alsa-lib'
  'libxss'
  'libxtst'
  'xdg-utils'
  'libsecret'
)
install=taskeract.install
options=('!strip')
source_x86_64=(
  "${pkgname}-${pkgver}-x86_64.deb::${url}/v${pkgver}/Taskeract_${pkgver}_amd64.deb"
)
source_aarch64=(
  "${pkgname}-${pkgver}-aarch64.deb::${url}/v${pkgver}/Taskeract_${pkgver}_arm64.deb"
)
sha256sums_x86_64=('498828f24513b4c5de7a083303d30e48471ad2779c4c6a36547e70810180ce53')
sha256sums_aarch64=('ada1e98bf65e4d2ef319c246ae6423565ce67f48d3d1e3d52745523cd87e616d')

prepare() {
  cd "${srcdir}"
  bsdtar -xf "${pkgname}-${pkgver}-${CARCH}.deb"
  bsdtar -xf data.tar.*
}

package() {
  # The app: the whole install folder of the deb
  install -dm755 "${pkgdir}/opt"
  cp -a "${srcdir}/opt/Taskeract" "${pkgdir}/opt/"

  # The package type the app reads to tell the user to update through pacman (the deb's own file says deb)
  printf 'pacman\n' > "${pkgdir}/opt/Taskeract/resources/package-type"

  # The window command and the documented service command (the install script grants the capability to the real
  # file, which the service command links to)
  install -dm755 "${pkgdir}/usr/bin"
  ln -sf /opt/Taskeract/taskeract "${pkgdir}/usr/bin/taskeract"
  ln -sf /opt/Taskeract/resources/bin/taskeract-node "${pkgdir}/usr/bin/taskeract-service"

  # Desktop entry
  install -Dm644 "${srcdir}/usr/share/applications/taskeract.desktop" "${pkgdir}/usr/share/applications/taskeract.desktop"

  # The open-source software lists (desktop and service)
  install -Dm644 "${srcdir}/usr/share/doc/taskeract/third-party-notices-desktop.json" "${pkgdir}/usr/share/doc/taskeract/third-party-notices-desktop.json"
  install -Dm644 "${srcdir}/usr/share/doc/taskeract/third-party-notices-service.json" "${pkgdir}/usr/share/doc/taskeract/third-party-notices-service.json"

  # Icons
  for icon in "${srcdir}"/usr/share/icons/hicolor/*/apps/taskeract.png; do
    [ -f "$icon" ] || continue
    size_dir="${icon#*hicolor/}"
    size_dir="${size_dir%%/apps*}"
    install -Dm644 "$icon" "${pkgdir}/usr/share/icons/hicolor/${size_dir}/apps/taskeract.png"
  done
}
