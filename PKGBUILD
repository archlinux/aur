# Maintainer: Richard Fleming <rfleming@acqusys.com>
# The release workflow fills in pkgver and both checksums from the promoted packages.
pkgname=taskeract
pkgver=3.1.0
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
sha256sums_x86_64=('3e282c976c5712f8d0f0cadc33adcbc6346823fb50d393e6e621a0f91daf31dc')
sha256sums_aarch64=('a1ba306a18ba4c34f89d867aace3bde2a1888dc0322658098f870ba9de010986')

prepare() {
  # A separate build host cannot check the user's computer, so startup also checks the database.
  local installed comparison
  if installed=$(pacman -Q "$pkgname" 2>/dev/null); then
    comparison=$(vercmp "${installed#* }" 2.3.0)
    if (( comparison < 0 )); then
      echo "This version of Taskeract can’t upgrade from 2.2 or earlier. Contact Taskeract support for help." >&2
      return 1
    fi
  fi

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

  # The window, service and CLI commands. Pacman checks for conflicts with these paths when installing the package.
  install -dm755 "${pkgdir}/usr/bin"
  ln -sf /opt/Taskeract/taskeract "${pkgdir}/usr/bin/taskeract"
  ln -sf /opt/Taskeract/resources/bin/taskeract-node "${pkgdir}/usr/bin/taskeract-service"
  ln -s /opt/Taskeract/resources/tools/tact "${pkgdir}/usr/bin/tact"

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
