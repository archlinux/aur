# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt skyline binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-skyline-bin
_app=skyline
pkgver=0.4.1
pkgrel=1
pkgdesc="A status bar for Hyprland: workspaces, tray, network, sound, battery and the next calendar event (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'wayland' 'fontconfig')
optdepends=('hyprland: workspaces and window title' 'wireplumber: volume' 'networkmanager: network name' 'notification-daemon: do not disturb, with Tidings or dunst' 'brightnessctl: backlight scroll' 'pacman-contrib: update count' 'soroi-dayglass: next calendar event')
provides=('soroi-skyline')
conflicts=('soroi-skyline')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('2716d3f528d604a1b3a122b53ffb6ffff0df2dcd0acbc721eabc84252fae1ee7')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 skyline "$pkgdir/usr/bin/skyline"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
