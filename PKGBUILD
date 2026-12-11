# Maintainer: Nicolas Audouin-Dubreuil <nicolas@audouindubreuil.fr>
# Contributor: Nicolas Audouin-Dubreuil <nicolas@audouindubreuil.fr>
# strata-manager-bin: official prebuilt binaries (upstream .deb), no compilation

pkgname=strata-manager-bin
pkgver=0.2.62
pkgrel=1
pkgdesc="Desktop manager for the official Strata runtime (Tauri v2 app, prebuilt binaries)"
arch=('x86_64')
url="https://github.com/hongfaqiu/strata-manager"
license=('MIT')
depends=(
  'webkit2gtk-4.1'
  'libayatana-appindicator'
  'gtk3'
  'librsvg'
  'gcr'
  'openssl'
  'dbus'
  'xdg-utils'
  'gnome-keyring'
  'libsecret'
  'p11-kit'
  'libcap-ng'
  'python-dbus'
  'sqlite'
)
provides=('strata-manager')
conflicts=('strata-manager' 'strata-manager-git')
source=(
  "Strata.Manager_${pkgver}_amd64.deb::https://github.com/hongfaqiu/strata-manager/releases/download/v${pkgver}/Strata.Manager_${pkgver}_amd64.deb"
  "LICENSE::https://raw.githubusercontent.com/hongfaqiu/strata-manager/v${pkgver}/LICENSE"
)
sha256sums=(
  'f4497ab64490280357e542fce599b3bbc5b7b0e93f2888b38fc01a2a9d60388a'
  '2beb36707b016f0dcaa78fd35d5de80310dbf70faea865cc915171f6e48ced6b'
)

package() {
  local deb="${srcdir}/deb"
  rm -rf "${deb}"
  mkdir -p "${deb}"
  # The .deb is an ar archive holding data.tar.gz with a /usr tree mirroring Arch layout.
  ar x --output "${deb}" "${srcdir}/Strata.Manager_${pkgver}_amd64.deb"
  tar -xf "${deb}/data.tar.gz" -C "${deb}"

  install -Dm755 "${deb}/usr/bin/strata-manager" "${pkgdir}/usr/bin/strata-manager"
  install -Dm755 "${deb}/usr/bin/strata-supervisor" "${pkgdir}/usr/bin/strata-supervisor"

  install -dm755 "${pkgdir}/usr/share"
  cp -r "${deb}/usr/share/icons" "${pkgdir}/usr/share/"

  # Upstream ships "Strata Manager.desktop" (with a space) and no Categories; normalize both.
  # Same file name as the source package (Tauri bundle id), so both variants show
  # up as the same application in the desktop menu.
  install -Dm644 "${deb}/usr/share/applications/Strata Manager.desktop" \
    "${pkgdir}/usr/share/applications/io.strata.manager.desktop"
  sed -i 's/^Categories=.*/Categories=Development;/' \
    "${pkgdir}/usr/share/applications/io.strata.manager.desktop"

  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
