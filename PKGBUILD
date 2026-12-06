# Maintainer: Lucy <https://github.com/PetLucy>
pkgname=viizeymix
pkgver=0.8.3
pkgrel=1
pkgdesc='VoiceMeeter-style PipeWire mixer, router, gate, and IntelliPan processor'
arch=('x86_64')
url='https://github.com/PetLucy/ViiZeyMix'
license=('GPL-3.0-or-later')
depends=(
  'python'
  'pyside6'
  'pipewire'
  'libpipewire'
  'wireplumber'
  'pipewire-pulse'
  'libpulse'
)
makedepends=('meson' 'ninja' 'pkgconf')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
# Replace this after the v0.8.3 tag is published.
sha256sums=('9efc0c3cd82f0b5bd2d399e9f27870a8839e9e09ce96c11f776b04e729174a0d')

build() {
  arch-meson "ViiZeyMix-$pkgver" build
  meson compile -C build
}

check() {
  meson test -C build --print-errorlogs
  python -m unittest discover -s "ViiZeyMix-$pkgver/tests" -p 'test_*.py' -v
}

package() {
  meson install -C build --destdir "$pkgdir"
}
