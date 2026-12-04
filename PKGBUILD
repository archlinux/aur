# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt standby binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-standby-bin
_app=standby
pkgver=0.2.0
pkgrel=1
pkgdesc="Power and idle settings for Hyprland laptops: power profiles, charge limit, idle timers and lid (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'hyprland' 'hypridle' 'tlp' 'polkit')
provides=('soroi-standby')
conflicts=('soroi-standby')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('23f22f501171d3f289e716e09ffba874cf618406bfff803453db138fc6ff44eb')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 standby "$pkgdir/usr/bin/standby"
  install -Dm644 standby.desktop "$pkgdir/usr/share/applications/standby.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/standby-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/standby.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/standby.svg"
  # Lets pkexec remember the password for a few minutes.
  install -Dm644 dev.soroi.standby.policy "$pkgdir/usr/share/polkit-1/actions/dev.soroi.standby.policy"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/standby-256.png "$pkgdir/usr/share/pixmaps/standby.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
