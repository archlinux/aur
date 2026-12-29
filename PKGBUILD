# Maintainer: Adhitya Thirumala <me at adhithirumala dot com>
# Repackages the Arch package from the GitHub release. The release workflow fills in pkgver and
# sha256sums, and attaches the result to each release.

pkgname=ferrune-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Native Matrix chat client built with Rune (prebuilt)"
arch=('x86_64')
url="https://github.com/adhi-thirumala/ferrune"
license=('AGPL-3.0-or-later')
depends=(
  glib2
  libxkbcommon
  wayland
  libxcb
  libx11
  libxcomposite
  libxdamage
  libxext
  libxfixes
  libxrandr
  vulkan-icd-loader
  libglvnd
  libdrm
  mesa
  libva
  fontconfig
  icu
  alsa-lib
  libpulse
  opus
  pipewire
  gstreamer
  gst-plugins-base
)
optdepends=(
  'xdg-desktop-portal: screen sharing on Wayland'
  'gst-plugins-good: audio, voice message and video playback'
  'gst-libav: H.264 and AAC playback'
  'gst-plugins-bad: more video formats'
  'geoclue: sharing your own location'
  'hunspell: spell check dictionaries'
)
provides=("ferrune=${pkgver}")
conflicts=(ferrune)
options=(!strip !debug)
source=("${url}/releases/download/v${pkgver}/ferrune-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums=(33c763a9cf25f325bde83e2c07a407b523d3fca0e70155279d0c8e15858c4adb)

package() {
  cp -a "${srcdir}/usr" "${pkgdir}/"
  mv "${pkgdir}/usr/share/licenses/ferrune" "${pkgdir}/usr/share/licenses/${pkgname}"
}
