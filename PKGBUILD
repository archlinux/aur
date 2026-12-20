# Maintainer: Alex S. <shantanna_at_hotmail_dot_com>

pkgname=deskdive-bin
pkgver=0.4.1
pkgrel=1
pkgdesc="Native Rust real-time voice and vision desktop control agent"
arch=('x86_64' 'aarch64')
url="https://github.com/lymvista/DeskDive"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs')
optdepends=(
  'grim: Wayland screen capture on wlroots compositors (Sway, Hyprland)'
  'spectacle: Wayland screen capture on KDE Plasma'
  'gst-plugins-base: ScreenCast capture via gst-launch-1.0 on GNOME'
  'gst-plugin-pipewire: PipeWire source for ScreenCast capture on GNOME'
  'xdg-desktop-portal: ScreenCast portal on Wayland (GNOME also needs xdg-desktop-portal-gnome)'
  'alsa-utils: arecord/aplay for local voice input and output'
)
provides=('deskdive')
conflicts=('deskdive' 'deskdive-git')

source_x86_64=("deskdive-${pkgver}-x86_64-unknown-linux-gnu.tar.gz::https://github.com/lymvista/DeskDive/releases/download/v${pkgver}/deskdive-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("deskdive-${pkgver}-aarch64-unknown-linux-gnu.tar.gz::https://github.com/lymvista/DeskDive/releases/download/v${pkgver}/deskdive-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('e4ee68918f1ed86cec87a62f3a5f2a192a8b5a0521c01ecdfff219a7a7921633')
sha256sums_aarch64=('e53839cca419d195a6786e9c94ca76111413f28c63df96d8bc0191f2b11924f9')

package() {
  install -Dm755 "$srcdir/deskdive" "$pkgdir/usr/bin/deskdive"

  install -Dm644 "$srcdir/LICENSE-MIT" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 "$srcdir/LICENSE-APACHE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
  install -Dm644 "$srcdir/NOTICE" "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
  install -d "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_LICENSES"
  install -m644 "$srcdir"/THIRD_PARTY_LICENSES/* "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_LICENSES/"
}
