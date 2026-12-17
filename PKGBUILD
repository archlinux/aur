# Maintainer: Muhammed Dali <dali.nira.12.1453kerinyoli@gmail.com>

# DaliNira's release archive, powered by Mozilla Gecko only: no QtWebEngine
# (Chromium) and no WebKitGTK. The archive carries the dedicated Gecko runtime
# as usr/lib/dalinira-browser/gecko.

pkgname=dalinira-bin
pkgver=9.1.3
pkgrel=1
pkgdesc="DaliNira Browser native binary package (Mozilla Gecko)"
arch=('x86_64')
url="https://github.com/Muhammed-Dali/DaliNira-Browser"
license=('GPL-3.0-only' 'MPL-2.0')
depends=(
  # DaliNira
  'ffmpeg'
  'bubblewrap'
  'glib2'
  'glibc'
  'libgcc'
  'libglvnd'
  'libpsl'
  # Built from source on Arch, the binary links libsecret (vault device key in
  # the Secret Service).
  'libsecret'
  # Native PipeWire audio-effects bridge (libpipewire-0.3), also for DRM/Widevine audio.
  'libpipewire'
  'libstdc++'
  'libxcb'
  'libxkbcommon'
  'openssl'
  'libevent'
  'libcap'
  'libseccomp'
  'zlib'
  'qt6-base'
  # dalinira-pac-sandbox evaluates PAC scripts with QJSEngine (libQt6Qml).
  'qt6-declarative'
  'qt6-imageformats'
  'qt6-svg'
  # Wayland + XWayland + X11 QPA/runtime libraries (no compositor forced).
  'qt6-wayland'
  'wayland'
  # Native Wayland GPU rendering (dma-buf import).
  'libdrm'
  'xcb-util-cursor'
  'sqlite'
  # The Gecko runtime (ELF dependencies of the GRE outside its own directory).
  'alsa-lib'
  'at-spi2-core'
  'cairo'
  'dbus'
  'fontconfig'
  'freetype2'
  'gdk-pixbuf2'
  'gtk3'
  'libx11'
  'libxcomposite'
  'libxcursor'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxi'
  'libxrandr'
  'libxrender'
  'pango'
  # Loaded by Gecko at run time: audio (PulseAudio/PipeWire), GL/EGL, fonts.
  'libpulse'
  'mesa'
  'ttf-font'
)
provides=('dalinira-browser' 'dalinira' 'dalinira-webmedia')
conflicts=('dalinira-browser' 'dalinira' 'dalinira-webmedia')
source=("dalinira-browser-${pkgver}-arch-x86_64.tar.zst::https://github.com/Muhammed-Dali/DaliNira-Browser/releases/download/v${pkgver}/dalinira-browser-${pkgver}-arch-x86_64.tar.zst")
sha256sums=('91dfded2eb0884c9e8b051b1df88e84058e5f334c43f2558c8ba6d7007fd1406')
options=('!strip' '!debug')

package() {
  install -dm755 "${pkgdir}/usr"
  cp -R "${srcdir}/usr/." "${pkgdir}/usr/"
  [ -x "${pkgdir}/usr/lib/dalinira-browser/gecko/firefox" ] || {
    echo "release archive lacks the Gecko runtime" >&2; return 1; }
  install -dm755 "${pkgdir}/usr/share/licenses/${pkgname}"
  # Mozilla's license texts for the bundled Gecko runtime.
  ln -s ../../../lib/dalinira-browser/gecko/licenses "${pkgdir}/usr/share/licenses/${pkgname}/gecko"
}
