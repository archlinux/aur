# Maintainer: Mikko Tuomikoski <me AT snoozyman DOT eu>

pkgname=kastio-bin
_pkgname=kastio
pkgver=0.2.0
pkgrel=1
pkgdesc="Cast the desktop screen and sound to an LG webOS TV or a USB iPad, and receive casts from an Android phone (prebuilt)"
arch=('x86_64')
url="https://github.com/Snoozyman/kastio"
license=('GPL-3.0-or-later' 'MIT OR Apache-2.0')
# The release bundles its own FFmpeg and x264; these come from the system.
depends=(
  'alsa-lib'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libpipewire'
  'libva'
  'libxkbcommon'
  'pipewire'
  'vulkan-icd-loader'
  'xdg-desktop-portal'
)
optdepends=(
  'xdg-desktop-portal-kde: screen sharing on KDE Plasma'
  'xdg-desktop-portal-gnome: screen sharing on GNOME'
  'xdg-desktop-portal-wlr: screen sharing on wlroots compositors'
  'libva-mesa-driver: hardware video encoding on AMD'
  'intel-media-driver: hardware video encoding on Intel'
  'libimobiledevice: cast to an iPad over USB (with the sideloaded receiver)'
  'usbmuxd: cast to an iPad over USB (with the sideloaded receiver)'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_bundle="${_pkgname}-${pkgver}-linux-x86_64"
source=("${_bundle}.tar.gz::${url}/releases/download/v${pkgver}/${_bundle}.tar.gz")
sha256sums=('8ab06b119d1d38e2bac6b47ebd4641c676e5da4890a22f238b1f1be57216382e')

package() {
  cd "${_bundle}"

  install -d "${pkgdir}/opt/${_pkgname}/lib"
  install -Dm755 kastio "${pkgdir}/opt/${_pkgname}/kastio"
  install -Dm755 lib/* -t "${pkgdir}/opt/${_pkgname}/lib/"

  install -d "${pkgdir}/usr/bin"
  ln -s "/opt/${_pkgname}/kastio" "${pkgdir}/usr/bin/kastio"

  install -Dm644 kastio.desktop "${pkgdir}/usr/share/applications/kastio.desktop"
  install -Dm644 kastio.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/kastio.svg"

  install -Dm644 LICENSE-MIT LICENSE-APACHE TRADEMARKS.md \
    -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
