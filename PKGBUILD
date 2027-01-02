# Maintainer: Raul Ricea <raultynyo2001@gmail.com>
pkgname=penguinwave-daemon-bin
pkgver=0.4.1
pkgrel=1
pkgdesc="Penguin Wave audio daemon and CLI: PipeWire sink management and headset ChatMix, no desktop required (prebuilt)"
arch=('x86_64')
url="https://github.com/TempesTech/PenguinWave"
license=('Apache-2.0')
provides=("penguinwave-daemon=$pkgver")
conflicts=('penguinwave-daemon')
depends=(
  'pipewire'
  'pipewire-pulse'
  'wireplumber'
  'hidapi'
)
optdepends=(
  'penguinwave: desktop interface'
  'polkit: install the udev rule from a client without editing it by hand'
)
options=('!strip' '!debug')
install="$pkgname.install"
# The package built from the matching source PKGBUILD in a clean Arch container.
source=("$url/releases/download/v$pkgver/penguinwave-daemon-$pkgver-1-x86_64.pkg.tar.zst")
sha256sums=('c0cd629e022325229c771debecf47f3a926e5cdc920faba9bacff33a7b506973')

package() {
  cp -a "$srcdir/usr" "$pkgdir/"

  mv "$pkgdir/usr/share/licenses/penguinwave-daemon" "$pkgdir/usr/share/licenses/$pkgname"
}
