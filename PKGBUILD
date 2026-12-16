# Maintainer: Nicolas Audouin-Dubreuil <nicolas@audouindubreuil.fr>
# Contributor: Nicolas Audouin-Dubreuil <nicolas@audouindubreuil.fr>
# strata-manager-bin: official prebuilt binaries (upstream .deb), no compilation

pkgname=strata-manager-bin
pkgver=0.2.68
pkgrel=1
pkgdesc="Desktop manager for the official Strata runtime (Tauri v2 app, prebuilt binaries)"
arch=('x86_64')
url="https://github.com/hongfaqiu/strata-manager"
license=('MIT')

# Upstream .deb ships stripped binaries with no debug symbols. The auto debug
# subpackage would be empty and conflicts across -bin/-git/source variants
# (same /usr/lib/debug/usr/bin/* paths, different package names).
options=(!debug)

depends=(
  'webkit2gtk-4.1'
  'libayatana-appindicator'
  'gtk3'
  'librsvg'
  'gcr'
  'openssl'
  'dbus'
  'xdg-utils'
  'libsecret'
  'p11-kit'
  'libcap-ng'
  'python-dbus'
  'sqlite'
)
optdepends=(
  'gnome-keyring: Secret Service backend for credential storage (GNOME)'
  'kwallet: Secret Service backend for credential storage (KDE Plasma)'
  'keepassxc: Secret Service backend for credential storage (alternative)'
)
provides=('strata-manager')
conflicts=('strata-manager' 'strata-manager-git')
source=(
  "Strata.Manager_${pkgver}_amd64.deb::https://github.com/hongfaqiu/strata-manager/releases/download/v${pkgver}/Strata.Manager_${pkgver}_amd64.deb"
  "LICENSE::https://raw.githubusercontent.com/hongfaqiu/strata-manager/v${pkgver}/LICENSE"
)
sha256sums=(
  '5cb1dfc9ed82ae8d7c935459c7429b967025fabc2982918fa8777a95727aa64d'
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
