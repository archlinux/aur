# Maintainer: liblaf <30631553+liblaf@users.noreply.github.com>
# SPDX-License-Identifier: 0BSD

pkgname=manggo
pkgver=1.4.1
pkgrel=1
pkgdesc='Desktop translation and screenshot OCR assistant'
arch=('x86_64' 'aarch64')
url='https://manggo.pylogmon.cn/'
license=('LicenseRef-Manggo-Proprietary' 'CC-BY-SA-3.0' 'CC-BY-4.0')
depends=(
  'glibc'
  'gst-plugins-base'
  'gst-plugins-good'
  'gtk4>=4.14'
  'hicolor-icon-theme'
)
optdepends=(
  'alsa-lib: ALSA audio capture and playback'
  'espeak-ng: system text-to-speech'
  'gst-libav: FFmpeg codecs for media playback'
  'gst-plugins-bad: additional GStreamer codecs and formats'
  'gst-plugins-ugly: additional GStreamer playback plugins'
  'gtk4-layer-shell: Wayland overlay window support'
  'libpipewire: Wayland screen capture'
  'libpulse: PulseAudio audio capture and playback'
  'libsecret: system keyring credential storage'
  'xdg-desktop-portal: desktop integration on Wayland (install a backend for your desktop)'
  'xdg-utils: open external links and files'
)
# Preserve bundled OCR models and prebuilt Go binaries.
options=('!strip' '!debug')
source_x86_64=("https://gitcode.com/Pylogmon/Manggo/releases/download/${pkgver}/manggo_${pkgver}_amd64.deb")
source_aarch64=("https://gitcode.com/Pylogmon/Manggo/releases/download/${pkgver}/manggo_${pkgver}_arm64.deb")
sha256sums_x86_64=('b2bba88978bea080f78c537b67f29415375c28dba1540cc2bd6117ba0cac4534')
sha256sums_aarch64=('4ee7a4cfd667141089a101e8ab590816de9d5407549f874fba7cc4f1710035f0')

package() {
  bsdtar -xf "${srcdir}/data.tar.gz" -C "${pkgdir}"

  install -Dm644 "${pkgdir}/opt/${pkgname}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
