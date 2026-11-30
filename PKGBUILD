# Maintainer: faetalize

pkgname=waytator
pkgver=1.7.0
pkgrel=1
pkgdesc='Fast screen capture and editing'
arch=('x86_64')
url='https://github.com/faetalize/waytator'
license=('GPL-3.0-or-later')
depends=('gtk4' 'libadwaita' 'gtk4-layer-shell' 'wayland' 'wl-clipboard'
         'ffmpeg' 'libva' 'libpipewire' 'rubberband' 'mesa' 'libglvnd')
optdepends=('tesseract: OCR support'
            'xdg-desktop-portal: screen recording, and screenshots on compositors without wlr-screencopy'
            'gifski: better looking GIF export')
makedepends=('meson' 'ninja' 'pkgconf' 'wayland-protocols' 'libdrm')
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::https://github.com/faetalize/waytator/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('4d49cd1ac28a49b2c75edefae079ddf5769d44959d79b6d8f0b4186e56106bd7')

build() {
  local meson_options=(
    --buildtype=release
  )

  # a build folder left from an older version would still point at its sources
  rm -rf build
  arch-meson "$pkgname-$pkgver" build "${meson_options[@]}"
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"

  install -Dm644 "$pkgname-$pkgver/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
