# Maintainer: sankity <rifkisani.rs@gmail.com>
pkgname=santhra-bin
pkgver=1.0.0
pkgrel=1
pkgdesc='Offline live captions and translation for system audio (prebuilt binaries)'
arch=('x86_64')
url='https://github.com/sankity/santhra'
license=('GPL-3.0-or-later')
depends=(
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libpipewire'
  'libpulse'
  'libstdc++'
  'libxkbcommon'
)
optdepends=(
  'libxkbcommon-x11: X11 session support'
  'pipewire: PipeWire audio daemon for system playback capture'
  'pipewire-pulse: per-application stream listing via pactl'
  'wayland: Wayland session support'
  'xdg-desktop-portal: native save dialogs, global shortcuts, and notifications'
)
provides=('santhra')
conflicts=('santhra')
options=('!strip' '!debug')
source_x86_64=(
  "${url}/releases/download/v${pkgver}/santhra-${pkgver}-linux-${CARCH}.tar.gz"
)
# Update this checksum with scripts/update-aur.sh after tagging a release.
sha256sums_x86_64=('7321042fc3451bbf3f5ffef01eaf20ee64e835f05b7c54dd59e95e62a73eb4bd')

package() {
  cd "santhra-${pkgver}-linux-${CARCH}"
  install -Dm755 bin/santhra-desktop "$pkgdir/usr/bin/santhra-desktop"
  install -Dm755 bin/santhra-cli "$pkgdir/usr/bin/santhra-cli"
  install -Dm755 bin/santhra-translate "$pkgdir/usr/lib/santhra/santhra-translate"

  install -Dm644 share/applications/com.sankity.santhra.desktop \
    "$pkgdir/usr/share/applications/com.sankity.santhra.desktop"
  install -Dm644 share/metainfo/com.sankity.santhra.metainfo.xml \
    "$pkgdir/usr/share/metainfo/com.sankity.santhra.metainfo.xml"
  install -Dm644 share/icons/hicolor/scalable/apps/com.sankity.santhra.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/com.sankity.santhra.svg"
  install -Dm644 share/icons/hicolor/symbolic/apps/com.sankity.santhra-symbolic.svg \
    "$pkgdir/usr/share/icons/hicolor/symbolic/apps/com.sankity.santhra-symbolic.svg"
  for size in 128 256 512; do
    install -Dm644 "share/icons/hicolor/${size}x${size}/apps/com.sankity.santhra.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/com.sankity.santhra.png"
  done

  install -Dm644 THIRD_PARTY_LICENSES.md \
    "$pkgdir/usr/share/licenses/${pkgname}/THIRD_PARTY_LICENSES.md"
}
