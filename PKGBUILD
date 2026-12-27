# Maintainer: Gustavo Martins <gustarmartins at users dot noreply dot github dot com>

pkgname=mornye-bin
_pkgname=mornye
pkgver=5.6.0
pkgrel=1
pkgdesc='Desktop music player and library manager built with Flutter and Rust'
arch=('x86_64' 'aarch64')
url='https://github.com/mornyeapp/Mornye'
license=('LGPL-3.0-only')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'cairo'
  'fontconfig'
  'gcc-libs'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gst-plugins-base-libs'
  'gstreamer'
  'gtk3'
  'harfbuzz'
  'hicolor-icon-theme'
  'json-glib'
  'libepoxy'
  'libglvnd'
  'libsecret'
  'mpv'
  'pango'
  'wayland'
  'xdg-desktop-portal'
  'xdg-desktop-portal-gtk'
)
optdepends=(
  'gst-plugins-base: additional GStreamer audio codecs'
  'gst-plugins-good: additional GStreamer audio codecs'
  'gnome-keyring: secure extension credentials if no Secret Service is running'
  'libayatana-appindicator: system tray icon support'
  'xdg-utils: open external links and folders'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source_x86_64=("https://github.com/mornyeapp/Mornye-Desktop/releases/download/v${pkgver}/Mornye-v${pkgver}-linux-amd64.deb")
source_aarch64=("https://github.com/mornyeapp/Mornye-Desktop/releases/download/v${pkgver}/Mornye-v${pkgver}-linux-arm64.deb")
sha256sums_x86_64=('d5d43273232021936703864bd956282301673e04e4c6e499eaee94ac27858636')
sha256sums_aarch64=('a95b1b3bb9293b60ed8a72ec04a9768c7179d143e164c7b230f7a6d4c4a4bb73')

package() {
  bsdtar -xf "${srcdir}"/data.tar.* -C "${pkgdir}"

  install -Dm644 "${pkgdir}/usr/share/doc/${_pkgname}/NOTICE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
