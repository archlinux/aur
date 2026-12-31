# Maintainer: Felitendo
# This PKGBUILD is updated automatically:
# https://github.com/Felitendo/PKGBUILDS

pkgname=kitty-tune-bin
pkgver=2.3.0
pkgrel=2
pkgdesc="SoundCloud and YouTube music player (upstream binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/alan7383/KittyTuneDesktop"
license=('GPL-3.0-only')
# Up to 1.x the .debs hold a Java app (jpackage bundles Java and FFmpeg).
# From 2.0 they hold a native executable with FFmpeg beside it. This list
# covers the system libraries of both.
depends=('alsa-lib' 'brotli' 'bzip2' 'cairo' 'dbus' 'expat' 'fontconfig'
         'freetype2' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3'
         'hicolor-icon-theme' 'libbsd' 'libgcc' 'libglvnd' 'libmd' 'libpng' 'libstdc++' 'libx11'
         'libxau' 'libxcb' 'libxdmcp' 'libxext' 'libxi' 'libxrender' 'libxtst'
         'pango' 'systemd-libs' 'xdg-utils' 'zlib')
provides=("kitty-tune=${pkgver}")
conflicts=('kitty-tune')
options=('!strip' '!debug')
source_x86_64=("${pkgname}-${pkgver}-x86_64.deb::https://github.com/alan7383/KittyTuneDesktop/releases/download/v${pkgver}/kitty-tune_${pkgver}_amd64.deb")
source_aarch64=("${pkgname}-${pkgver}-aarch64.deb::https://github.com/alan7383/KittyTuneDesktop/releases/download/v${pkgver}/kitty-tune_${pkgver}_arm64.deb")
noextract=("${pkgname}-${pkgver}-x86_64.deb" "${pkgname}-${pkgver}-aarch64.deb")
sha256sums_x86_64=('84c0cd31f2fe58ad69db6be73d1f6037bcace76d8978f9d484e796c1d55183d1')
sha256sums_aarch64=('14d780a72a8f763021dde0d7c20cb65d1a569b4a1bfa0e3d3240c43922c1c5da')

package() {
  bsdtar -xOf "$srcdir/${pkgname}-${pkgver}-${CARCH}.deb" 'data.tar.*' \
    | bsdtar -xpf - -C "$pkgdir"
  local apps="$pkgdir/usr/share/applications"

  install -d "$pkgdir/usr/bin"
  if [[ -x "$pkgdir/opt/KittyTune/KittyTune" ]]; then
    # 2.0 and later: a native executable in /opt/KittyTune. The .deb ships
    # its menu entry and icons, renamed here to the 1.x names. The entry's
    # StartupWMClass still matches the window.
    ln -s /opt/KittyTune/KittyTune "$pkgdir/usr/bin/kitty-tune"
    mv "$apps/KittyTune.desktop" "$apps/kitty-tune.desktop"
    local icon
    for icon in "$pkgdir"/usr/share/icons/hicolor/*/apps/KittyTune.png; do
      mv "$icon" "${icon%/*}/kittytune.png"
    done
    rm -rf "$pkgdir/usr/share/doc"
  else
    # 1.x: a Java app in /opt/kitty-tune. The .deb registers its menu entry
    # through postinst, which pacman never executes.
    ln -s /opt/kitty-tune/bin/KittyTune "$pkgdir/usr/bin/kitty-tune"
    install -Dm644 "$pkgdir/opt/kitty-tune/lib/kitty-tune-KittyTune.desktop" \
      "$apps/kitty-tune.desktop"
    install -Dm644 "$pkgdir/opt/kitty-tune/lib/KittyTune.png" \
      "$pkgdir/usr/share/icons/hicolor/512x512/apps/kittytune.png"
  fi
  sed -i \
    -e 's|^Exec=.*|Exec=kitty-tune %U|' \
    -e 's|^Icon=.*|Icon=kittytune|' \
    -e 's|^Categories=.*|Categories=AudioVideo;Audio;Player;|' \
    -e '/^MimeType=$/d' \
    "$apps/kitty-tune.desktop"

  # The in-app updater installs upstream's differently named kitty-tune
  # package. The conflict above prevents an unattended replacement; use an
  # AUR helper to update kitty-tune-bin instead. Upstream's app detects a
  # kitty-tune-bin install and points to the AUR helper.
}
