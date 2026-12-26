# Maintainer: Lucy <https://github.com/PetLucy>
pkgname=viizeymix
pkgver=0.8.4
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
# Replace this after the v0.8.4 tag is published.
sha256sums=('86c779902a56a1f14593f3ca52d0bd5a854883e187c85988e4d9a79d2b79785d')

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
