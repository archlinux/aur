# Maintainer: AnandRift <https://github.com/Anand-Rift>    Email:- <anand.anandrift@gmail.com>
pkgname=xfce4-riftnetwork-plugin
pkgver=0.5.0
pkgrel=1
pkgdesc="KDE-style Wi-Fi and Bluetooth panel plugin for Xfce (X11 + Wayland)"
arch=('x86_64' 'aarch64')
url="https://github.com/Anand-Rift/xfce4-riftnetwork-plugin"
license=('GPL-3.0-or-later')
depends=(
  'xfce4-panel>=4.18'
  'gtk3'
  'libnm'
  'bluez'
  'gtk-layer-shell'
  'nm-connection-editor'
  'blueman'
)
makedepends=('meson' 'ninja')
provides=('xfce4-riftcombined-plugin')
replaces=('xfce4-riftcombined-plugin' 'xfce4-riftcombined-plugin-debug')
conflicts=('xfce4-riftcombined-plugin' 'xfce4-riftcombined-plugin-debug' 'xfce4-riftnetwork-plugin-git')
install="$pkgname.install"
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('ac70d027a309bf2389c6d3443dad8f586cd2a1b998dfdf51b15e30b0962d83d8')

build() {
  arch-meson "$pkgname-$pkgver" build
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"
  install -Dm644 "$pkgname-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
