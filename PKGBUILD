# Maintainer: Alper Ortac <alportac@gmail.com>
pkgname=videorc-bin
pkgver=0.39.16
pkgrel=1
pkgdesc='Multistream studio and screen recorder with scenes, camera and simulcast (prebuilt)'
arch=('x86_64')
url='https://github.com/TheOrcDev/videorc'
# The app is AGPL; the bundled FFmpeg, ONNX Runtime and live backgrounds are not.
license=('AGPL-3.0-only' 'LGPL-3.0-only' 'MIT' 'LicenseRef-MIT-Commons-Clause')
# Several of these are loaded at run time, so namcap does not see them.
# ttf-dejavu: the app crashes at startup when none of the UI fonts it knows exists.
depends=(
  'glibc' 'libgcc' 'libstdc++' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11'
  'libx11' 'wayland' 'vulkan-icd-loader' 'libglvnd' 'fontconfig'
  'alsa-lib' 'libpulse' 'libpipewire' 'xdg-desktop-portal' 'ttf-dejavu'
  'hicolor-icon-theme'
)
optdepends=(
  'pipewire: screen capture'
  'pipewire-pulse: desktop audio capture through PipeWire'
  'xdg-desktop-portal-hyprland: screen capture on Hyprland'
  'xdg-desktop-portal-gnome: screen capture on GNOME'
  'xdg-desktop-portal-kde: screen capture on KDE Plasma'
  'vulkan-driver: GPU rendering'
  'libva-driver: hardware video encoding'
  'org.freedesktop.secrets: account sign-in and saved folder access'
  'v4l2loopback-dkms: virtual camera output'
  'polkit: load the virtual camera module from the app'
  'libjpeg-turbo: faster MJPEG camera decoding'
)
provides=("videorc=$pkgver")
conflicts=('videorc')
options=('!strip' '!debug')
source=("videorc-${pkgver}-linux-x64.AppImage::$url/releases/download/v${pkgver}/Videorc-${pkgver}-linux-x64.AppImage"
        "videorc-${pkgver}-THIRD_PARTY_NOTICES.md::https://raw.githubusercontent.com/TheOrcDev/videorc/v${pkgver}/THIRD_PARTY_NOTICES.md")
noextract=("videorc-${pkgver}-linux-x64.AppImage")
sha256sums=('2a94f7aa452f5b64ea066d85aeb845258d178a3a33518d97e68d5e29f7dfb260'
            '0ebed5a067c645f51c587d594a0e987de0edd752eaa8da070795c01d3428de08')

prepare() {
  chmod +x "videorc-${pkgver}-linux-x64.AppImage"
  "./videorc-${pkgver}-linux-x64.AppImage" --appimage-extract > /dev/null
  # Point the entry at the installed command instead of the AppImage's AppRun.
  sed -i -e 's/^Exec=AppRun/Exec=videorc/' -e '/^X-AppImage-Version=/d' \
    squashfs-root/videorc.desktop
  grep -q '^Exec=videorc ' squashfs-root/videorc.desktop
}

package() {
  cd "$srcdir/squashfs-root"
  # The app finds its backend and resources beside its real executable path.
  install -Dm755 -t "$pkgdir/opt/videorc" Videorc videorc-backend videorc-mcp
  cp -r --no-preserve=ownership resources "$pkgdir/opt/videorc/"
  chmod -R u=rwX,go=rX "$pkgdir/opt/videorc"
  install -d "$pkgdir/usr/bin"
  ln -s /opt/videorc/Videorc "$pkgdir/usr/bin/videorc"
  install -Dm644 videorc.desktop "$pkgdir/usr/share/applications/videorc.desktop"
  install -Dm644 usr/share/icons/hicolor/256x256/apps/videorc.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/videorc.png"

  local licenses="$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 "$srcdir/videorc-${pkgver}-THIRD_PARTY_NOTICES.md" \
    "$licenses/THIRD_PARTY_NOTICES.md"
  install -d "$licenses"
  ln -s /opt/videorc/resources/ffmpeg/LICENSE.txt "$licenses/ffmpeg-LICENSE.txt"
  ln -s /opt/videorc/resources/onnxruntime/LICENSE "$licenses/onnxruntime-LICENSE"
  ln -s /opt/videorc/resources/onnxruntime/ThirdPartyNotices.txt \
    "$licenses/onnxruntime-ThirdPartyNotices.txt"
  ln -s /opt/videorc/resources/licenses/rnnoise-rs/LICENSE.txt \
    "$licenses/rnnoise-rs-LICENSE.txt"
}
