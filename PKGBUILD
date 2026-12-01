# Maintainer: Kozika <kozikakkozika+aur at gmail dot com>

pkgname=luma-bin
pkgver=5.0.0
pkgrel=1
pkgdesc='Official Frida GUI for interactive dynamic instrumentation (prebuilt binary)'
arch=('x86_64')
url='https://luma.frida.re/'
license=('MIT')
depends=(
  'at-spi2-core'
  'cairo'
  'curl'
  'fontconfig'
  'freetype2'
  'gdk-pixbuf2'
  'glib-networking'
  'glib2'
  'glibc'
  'graphene'
  'graphite'
  'gtk4'
  'gtksourceview5'
  'harfbuzz'
  'hicolor-icon-theme'
  'json-glib'
  'libadwaita'
  'libbpf'
  'libepoxy'
  'libffi'
  'libgcc'
  'libgee'
  'libnghttp2'
  'libngtcp2'
  'libnice'
  'librsvg'
  'libsoup3'
  'libstdc++'
  'libusb'
  'libx11'
  'libxml2-legacy'
  'libzip'
  'lz4'
  'openssl'
  'pango'
  'qemu-img'
  'qemu-system-aarch64'
  'qemu-system-arm'
  'qemu-system-x86'
  'sqlite'
  'util-linux-libs'
  'vulkan-icd-loader'
  'xz'
  'zlib'
)
optdepends=(
  'alsa-lib: ALSA audio backend'
  'jack: JACK audio backend'
  'libpulse: PulseAudio audio backend'
)
provides=('luma')
conflicts=('luma')
options=('!strip')
install=luma.install
source=("${pkgname}-${pkgver}.pkg.tar.zst::https://github.com/frida/luma/releases/download/${pkgver}/luma-${pkgver}-arch-x86_64.pkg.tar.zst")
noextract=("${pkgname}-${pkgver}.pkg.tar.zst")
sha256sums=('381ca16b55ba6ce9dc9e5882e7b70c8e25ba0c50ce31255a3c1f43ae9998654e')

package() {
  bsdtar -xf "${srcdir}/${pkgname}-${pkgver}.pkg.tar.zst" -C "${pkgdir}" usr
}
