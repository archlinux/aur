# Maintainer: Doridian <archlinux at doridian dot net>

pkgname=polymath-stage
pkgver=1.5.0.5
pkgrel=1
pkgdesc='Advanced keyboard layout customization tool for Flux keyboards (dev build)'
arch=('x86_64')
url='https://fluxkeyboard.com/updates-stage/polymath/linux/deb/'
license=('custom')
makedepends=('binutils' 'tar' 'zstd' 'xz')
depends=(
  'alsa-lib' 'at-spi2-core' 'cairo' 'desktop-file-utils' 'fontconfig'
  'freetype2' 'fribidi' 'gcc-libs' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3'
  'harfbuzz' 'libayatana-appindicator' 'libayatana-indicator'
  'libdbusmenu-glib' 'libdrm' 'libepoxy' 'libglvnd' 'libgles2'
  'libpulse' 'libsecret' 'libusb' 'libva' 'libx11' 'libxcb'
  'mesa' 'pango' 'systemd-libs' 'wayland' 'xz' 'zlib'
)
conflicts=('polymath')
options=('!strip' '!debug' '!lto')
source=(
  "https://fluxkeyboard.com/updates-stage/polymath/linux/deb/polymath_${pkgver}_amd64.deb"
  'udev.rules'
)
sha256sums=(
  '7e963d2aa5e1ceec5d40c0749ee8b6361235708d303ca42a9db1130d27d30b97'
  'SKIP'
)

build() {
  cd "${srcdir}"
  rm -rf data && mkdir data

  tar -C data -xf data.tar*

  rm -rf data/etc/polkit-1
  chmod -R g-w data
}

package() {
  mkdir "${pkgdir}/opt"
  cp -r "${srcdir}/data/opt/polymath" "${pkgdir}/opt/"
  cp -r "${srcdir}/data/usr" "${pkgdir}/"
  install -Dm644 "${srcdir}/udev.rules" "${pkgdir}/usr/lib/udev/rules.d/95-polymath.rules"
}

# vim:set ts=2 sw=2 et:
