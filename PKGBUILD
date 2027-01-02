# Maintainer: Raul Ricea <raultynyo2001@gmail.com>
pkgname=penguinwave-bin
pkgver=0.4.1
pkgrel=1
pkgdesc="PipeWire virtual-sink manager and headset ChatMix control for Linux (prebuilt)"
arch=('x86_64')
url="https://github.com/TempesTech/PenguinWave"
license=('Apache-2.0')
provides=("penguinwave=$pkgver")
conflicts=('penguinwave')
# Names the prebuilt daemon: an AUR helper resolving plain penguinwave-daemon
# would compile it.
depends=(
  'penguinwave-daemon-bin'
  'webkit2gtk-4.1'
  'gtk3'
  'libayatana-appindicator'
)
optdepends=(
  'polkit: privileged udev-rule install from the in-app Maintenance page'
)
options=('!strip' '!debug')
# The package built from the matching source PKGBUILD in a clean Arch container.
source=("$url/releases/download/v$pkgver/penguinwave-$pkgver-1-x86_64.pkg.tar.zst")
sha256sums=('963c3cf8272211ab8293aab4c89304120740d569af47cc501fda36c5054b9e5d')

package() {
  cp -a "$srcdir/usr" "$pkgdir/"

  mv "$pkgdir/usr/share/licenses/penguinwave" "$pkgdir/usr/share/licenses/$pkgname"
}
