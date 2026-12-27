# Maintainer: faetalize

pkgname=waytator
pkgver=1.8.0
pkgrel=1
pkgdesc='Fast screen capture and editing'
arch=('x86_64')
url='https://github.com/faetalize/waytator'
license=('GPL-3.0-or-later')
depends=('gtk4' 'libadwaita' 'gtk4-layer-shell' 'wayland' 'wl-clipboard'
         'ffmpeg' 'libva' 'libpipewire' 'rubberband' 'mesa' 'libglvnd')
optdepends=('tesseract: OCR support'
            'xdg-desktop-portal: screen recording, and screenshots on compositors without wlr-screencopy'
            'gifski: better looking GIF export'
            'polkit: showing shortcuts on recordings')
makedepends=('meson' 'ninja' 'pkgconf' 'wayland-protocols' 'libdrm')
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::https://github.com/faetalize/waytator/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('8868e90d124a58165e90562a362a52803e3ca9f9294e53e51b61e13baaa38d2b')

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
