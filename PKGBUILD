# Maintainer: Daniel Azevedo <daniazevedo77@posteo.net>

pkgname=utumno
pkgver=0.5.2
pkgrel=1
pkgdesc="Quickshell desktop shell for Wayland compositors (bar, launcher, dashboard, greeter)"
arch=('any')
url="https://github.com/dani-77/utumno"
license=('MIT')
# Unlike the Void template, quickshell is listed here: an unversioned
# dependency never holds back pacman upgrades.
depends=('quickshell' 'power-profiles-daemon' 'alsa-utils' 'alsa-tools'
         'brightnessctl' 'wireless_tools' 'iw' 'curl' 'eww' 'dgop')
makedepends=('rsync')
optdepends=(
  'upower: battery widget'
  'networkmanager: network widget'
  'matugen: wallpaper-based color palette'
  'lm_sensors: CPU temperature in the dashboard (falls back to thermal_zone0)'
  'cmus: music controls in the dashboard and the music picker'
  'ffmpeg: album/artist tags in the music picker (ffprobe)'
  'tmux: start cmus headless from the dashboard'
  'screen: start cmus headless from the dashboard (if tmux is missing)'
  'xdg-user-dirs: music picker follows XDG_MUSIC_DIR'
  'greetd: native login greeter (greeter/, set up manually)'
  'dwl: compositor hosting the greeter (utumno greeter)'
  'xorg-xinit: X11 sessions from the greeter (startx)'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('36286cbc7dd5aaa25c046f5a422502ef282a40b0174a9225ff4a3842e4f39e13')

package() {
    cd "$pkgname-$pkgver"
    make DESTDIR="$pkgdir" install
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
