# Maintainer: liblaf <30631553+liblaf@users.noreply.github.com>
# SPDX-License-Identifier: 0BSD

pkgname=manggo
pkgver=1.3.11
pkgrel=1
pkgdesc='Desktop translation and screenshot OCR assistant'
arch=('x86_64' 'aarch64')
url='https://manggo.pylogmon.cn/'
license=('LicenseRef-Manggo-Proprietary' 'CC-BY-SA-3.0' 'CC-BY-4.0')
depends=(
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
)
optdepends=(
  'alsa-lib: ALSA audio capture and playback'
  'gtk-layer-shell: Wayland overlay window support'
  'libayatana-appindicator: system tray icon support'
  'libpipewire: PipeWire audio and screen capture integration'
  'libpulse: PulseAudio audio capture and playback'
  'libsecret: system keyring credential storage'
  'webkit2gtk-4.1: embedded web view support'
  'xdg-desktop-portal: desktop integration on Wayland (install a backend for your desktop)'
  'xdg-utils: open external links and files'
)
# Preserve bundled OCR models and prebuilt Go binaries.
options=('!strip' '!debug')
source_x86_64=("https://gitcode.com/Pylogmon/Manggo/releases/download/${pkgver}/manggo_${pkgver}_amd64.deb")
source_aarch64=("https://gitcode.com/Pylogmon/Manggo/releases/download/${pkgver}/manggo_${pkgver}_arm64.deb")
sha256sums_x86_64=('fb4e6aee1f77ee9117351ee2e22d907ba96f609595738e08f3c1fb3d7785292a')
sha256sums_aarch64=('d2c96ddd7d1fd9dc9c3efffece8f0c5f7f048f690dec9b510e4d9a302cb17348')

package() {
  bsdtar -xf "${srcdir}/data.tar.gz" -C "${pkgdir}"

  install -d "${pkgdir}/usr/lib"
  mv "${pkgdir}/opt/manggo" "${pkgdir}/usr/lib/${pkgname}"
  rmdir "${pkgdir}/opt"
  ln -sf "/usr/lib/${pkgname}/manggo" "${pkgdir}/usr/bin/manggo"
  grep -qx 'Exec=/opt/manggo/manggo' "${pkgdir}/usr/share/applications/manggo.desktop"
  sed -i 's|^Exec=/opt/manggo/manggo$|Exec=/usr/bin/manggo|' \
    "${pkgdir}/usr/share/applications/manggo.desktop"

  install -Dm644 "${pkgdir}/usr/lib/${pkgname}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
