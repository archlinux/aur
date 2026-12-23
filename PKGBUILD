# Maintainer: dlock
# The source of this file is packaging/aur/PKGBUILD in https://github.com/daedlock/hyperbox.
# packaging/aur/publish.sh sets pkgver and the checksums for a release.
#
# The tarball holds the files of the AppImage (the same build): Hyperbox with its own Qt and
# Qt WebEngine, in /opt/hyperbox. The system gives only the libraries the AppImage leaves out.
# Its updater does nothing here (no Velopack install context, and the package marker
# /opt/hyperbox/package.json): pacman updates it.
pkgname=hyperbox-bin
pkgver=0.1.77
pkgrel=1
pkgdesc='Hyper fast email client for the modern human, written in Rust'
arch=('x86_64' 'aarch64')
url='https://hyperbox.email'
license=('GPL-3.0-or-later')
# What the bundled Qt leaves to the system (ldd of every file on a bare Arch Linux).
depends=(
  'alsa-lib' 'fontconfig' 'freetype2' 'gcc-libs' 'glibc' 'hicolor-icon-theme' 'libglvnd'
  'libx11' 'libxcb' 'mesa' 'wayland'
)
optdepends=(
  'gnome-keyring: keeps account secrets (or another Secret Service, such as KeePassXC or kwallet)'
  'xdg-desktop-portal: start at login and background permission'
)
provides=('hyperbox')
conflicts=('hyperbox')
# The bundled libraries are already stripped, and their RPATHs point into /opt/hyperbox.
options=('!debug' '!strip')
_release="https://github.com/daedlock/hyperbox/releases/download/v${pkgver}"
source_x86_64=("${_release}/hyperbox-${pkgver}-x86_64.tar.gz")
source_aarch64=("${_release}/hyperbox-${pkgver}-aarch64.tar.gz")
sha256sums_x86_64=('7db2255514c34c2374292a124d3d6be1a8bde3d26b896b91f42184a0d6e5237c')
sha256sums_aarch64=('cb1555140c0ca75b283b42b60ddf8792b070c9f1052faf2e86578ef064b2e9d5')

package() {
  local app=opt/hyperbox share="${srcdir}/opt/hyperbox/usr/share"
  install -d "${pkgdir}/opt"
  cp -a "${srcdir}/${app}" "${pkgdir}/opt/"
  # The package marker (docs/release.md): the app never updates itself and names this command.
  printf '{"manager":"pacman","package":"%s","update":"yay -Syu %s"}\n' "${pkgname}" "${pkgname}" \
    > "${pkgdir}/${app}/package.json"
  install -d "${pkgdir}/usr/bin"
  ln -s "/${app}/AppRun" "${pkgdir}/usr/bin/hyperbox"
  install -Dm644 "${share}/applications/email.hyperbox.Hyperbox.desktop" \
    "${pkgdir}/usr/share/applications/email.hyperbox.Hyperbox.desktop"
  install -d "${pkgdir}/usr/share/dbus-1/services"
  printf '[D-BUS Service]\nName=email.hyperbox.Hyperbox\nExec=/%s/AppRun --background\n' "${app}" \
    > "${pkgdir}/usr/share/dbus-1/services/email.hyperbox.Hyperbox.service"
  # Older tarballs have no AppStream entry.
  if [[ -f "${share}/metainfo/email.hyperbox.Hyperbox.metainfo.xml" ]]; then
    install -Dm644 "${share}/metainfo/email.hyperbox.Hyperbox.metainfo.xml" \
      "${pkgdir}/usr/share/metainfo/email.hyperbox.Hyperbox.metainfo.xml"
  fi
  install -d "${pkgdir}/usr/share/icons"
  cp -a "${share}/icons/hicolor" "${pkgdir}/usr/share/icons/"
  install -Dm644 "${share}/licenses/hyperbox/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
