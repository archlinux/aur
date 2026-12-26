# Maintainer: Felitendo
# This PKGBUILD is updated automatically:
# https://github.com/Felitendo/PKGBUILDS

pkgname=remoteman-host-bin
pkgver=0.1.41
pkgrel=1
pkgdesc="Share the desktop of this computer with your remoteman devices, on GNOME, KDE Plasma and Hyprland (upstream AppImage)"
arch=('x86_64')
url="https://github.com/ruxnlabs/remoteman"
license=('LicenseRef-RUXN-Personal-1.1' 'LGPL-2.1-or-later' 'BSD-2-Clause' 'BSD-3-Clause')
# The AppImage brings its own FFmpeg, dav1d, openh264 and opus. These are the
# libraries the rest links (readelf -d) or loads at run time, and wireplumber
# for wpctl.
depends=('fontconfig' 'glibc' 'hicolor-icon-theme' 'libdrm' 'libgcc' 'libglvnd'
         'libpipewire' 'libstdc++' 'libva' 'libxcb' 'libxkbcommon'
         'libxkbcommon-x11' 'mesa' 'pam' 'systemd' 'vulkan-driver'
         'vulkan-icd-loader' 'wayland' 'wireplumber' 'zlib')
optdepends=('intel-media-driver: hardware encoding on Intel GPUs'
            'libkscreen: size and refresh rate of the extra display on KDE Plasma'
            'nvidia-utils: hardware encoding on NVIDIA GPUs'
            'xdg-desktop-portal-kde: sharing on KDE Plasma')
provides=('remoteman-host')
conflicts=('remoteman-host')
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}.AppImage::https://files.ruxn.com/p/remoteman/remoteman-host-${pkgver}-x86_64.AppImage")
noextract=("${pkgname}-${pkgver}.AppImage")
sha256sums=('0be626b27783d89819df2aeae2030d98aaac52193c3ddc8bd7d1bbd6a70c3fd5')

prepare() {
  chmod +x "$srcdir/${pkgname}-${pkgver}.AppImage"
  "$srcdir/${pkgname}-${pkgver}.AppImage" --appimage-extract > /dev/null
}

package() {
  local _root="$srcdir/squashfs-root"

  # usr/lib/remoteman is the path in upstream's user service, and the agent
  # finds its libraries in lib next to it (RUNPATH). usr/lib/fallback has
  # copies of system libraries for distributions without them, so it stays out.
  # Without AppRun the app does not update itself.
  install -Dm755 "$_root/usr/bin/remoteman-tray" -t "$pkgdir/usr/bin"
  install -Dm755 "$_root/usr/lib/remoteman/remoteman-agent" -t "$pkgdir/usr/lib/remoteman"
  install -Dm755 "$_root"/usr/lib/remoteman/lib/*.so* -t "$pkgdir/usr/lib/remoteman/lib"

  # Remoteman Host turns this service on and off. The root daemon (remotemand),
  # which shares the login screen, is left out: upstream's install script
  # copies it to /usr/local and /etc and updates it there, behind pacman's back.
  install -Dm644 "$_root/usr/share/remoteman/systemd/user/remoteman-host.service" \
    -t "$pkgdir/usr/lib/systemd/user"

  install -Dm644 "$_root/usr/share/applications/dev.remoteman.Host.desktop" \
    -t "$pkgdir/usr/share/applications"
  install -Dm644 "$_root/usr/share/icons/hicolor/scalable/apps/dev.remoteman.Host.svg" \
    -t "$pkgdir/usr/share/icons/hicolor/scalable/apps"
  install -Dm644 "$_root"/usr/share/icons/hicolor/symbolic/apps/*.svg \
    -t "$pkgdir/usr/share/icons/hicolor/symbolic/apps"

  install -Dm644 "$_root"/usr/share/licenses/remoteman/{remoteman,FFmpeg,libdav1d,libopenh264,libopus}* \
    -t "$pkgdir/usr/share/licenses/$pkgname"
}
