# Maintainer: Felitendo
# This PKGBUILD is updated automatically:
# https://github.com/Felitendo/PKGBUILDS

pkgname=remoteman-viewer-bin
pkgver=0.1.41
pkgrel=1
pkgdesc="Remote desktop viewer with hardware-decoded video, sound, camera, pen and game controllers (upstream AppImage)"
arch=('x86_64')
url="https://github.com/ruxnlabs/remoteman"
license=('LicenseRef-RUXN-Personal-1.1' 'LGPL-2.1-or-later' 'BSD-2-Clause' 'BSD-3-Clause')
# The AppImage brings its own FFmpeg, dav1d, openh264 and opus. These are the
# libraries the rest links (readelf -d) or loads at run time.
depends=('fontconfig' 'glibc' 'hicolor-icon-theme' 'libdrm' 'libgcc' 'libglvnd'
         'libpipewire' 'libstdc++' 'libva' 'libxcb' 'libxkbcommon'
         'libxkbcommon-x11' 'vulkan-driver' 'vulkan-icd-loader' 'wayland' 'zlib')
optdepends=('avahi: find computers on the local network'
            'intel-media-driver: hardware decoding on Intel GPUs'
            'mesa: hardware decoding on AMD GPUs'
            'nvidia-utils: hardware decoding on NVIDIA GPUs'
            'org.freedesktop.secrets: remember the password of a computer')
provides=('remoteman-viewer')
conflicts=('remoteman-viewer')
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}.AppImage::https://files.ruxn.com/p/remoteman/remoteman-viewer-${pkgver}-x86_64.AppImage")
noextract=("${pkgname}-${pkgver}.AppImage")
sha256sums=('f409a63e353ce55b35e2c1667040095724100868f0e8987721c18a58e6f0bfdf')

prepare() {
  chmod +x "$srcdir/${pkgname}-${pkgver}.AppImage"
  "$srcdir/${pkgname}-${pkgver}.AppImage" --appimage-extract > /dev/null
}

package() {
  local _root="$srcdir/squashfs-root"

  # The program finds its libraries in ../lib (RUNPATH). usr/lib/fallback has
  # copies of system libraries for distributions without them, so it stays out.
  # Without AppRun the app does not update itself.
  install -Dm755 "$_root/usr/bin/remoteman" -t "$pkgdir/opt/$pkgname/bin"
  install -Dm755 "$_root"/usr/lib/*.so* -t "$pkgdir/opt/$pkgname/lib"
  install -d "$pkgdir/usr/bin"
  ln -s "/opt/$pkgname/bin/remoteman" "$pkgdir/usr/bin/remoteman"

  install -Dm644 "$_root/usr/share/applications/dev.remoteman.Viewer.desktop" \
    -t "$pkgdir/usr/share/applications"
  install -Dm644 "$_root/usr/share/icons/hicolor/scalable/apps/dev.remoteman.Viewer.svg" \
    -t "$pkgdir/usr/share/icons/hicolor/scalable/apps"
  install -Dm644 "$_root"/usr/share/icons/hicolor/symbolic/apps/*.svg \
    -t "$pkgdir/usr/share/icons/hicolor/symbolic/apps"

  install -Dm644 "$_root"/usr/share/licenses/remoteman/{remoteman,FFmpeg,libdav1d,libopenh264,libopus}* \
    -t "$pkgdir/usr/share/licenses/$pkgname"
}
