# Maintainer: Gustavo Martins <gustarmartins at users dot noreply dot github dot com>

pkgname=mornye-bin
_pkgname=mornye
pkgver=5.5.5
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
  'xdg-utils: open external links and folders'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source_x86_64=("https://github.com/mornyeapp/Mornye-Desktop/releases/download/v${pkgver}/Mornye-v${pkgver}-linux-amd64.deb")
source_aarch64=("https://github.com/mornyeapp/Mornye-Desktop/releases/download/v${pkgver}/Mornye-v${pkgver}-linux-arm64.deb")
sha256sums_x86_64=('235cf3fceb563d37f733e3c4f2a78254fe890dc9708217006b1374255d2f5b26')
sha256sums_aarch64=('9c367ff64bb1e0b0a77428d5474fb75f887debdfd6914737da725cb7a02d0b6e')

package() {
  bsdtar -xf "${srcdir}"/data.tar.* -C "${pkgdir}"

  install -Dm644 "${pkgdir}/usr/share/doc/${_pkgname}/NOTICE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
