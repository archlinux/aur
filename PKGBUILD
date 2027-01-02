# Maintainer: Gustavo Martins <gustarmartins at users dot noreply dot github dot com>

pkgname=mornye-bin
_pkgname=mornye
pkgver=5.6.7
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
sha256sums_x86_64=('fbd3174420f764e1bcb95dce552d411ea198937740d7ae0f0e161413802f762b')
sha256sums_aarch64=('a3b7b0c15d019e4bd6572a6bdbedda419ee9086cf81087029efcfd964cbbb2ec')

package() {
  bsdtar -xf "${srcdir}"/data.tar.* -C "${pkgdir}"

  install -Dm644 "${pkgdir}/usr/share/doc/${_pkgname}/NOTICE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
