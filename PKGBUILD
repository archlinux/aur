# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt lineup binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-lineup-bin
_app=lineup
pkgver=0.4.1
pkgrel=1
pkgdesc="A clean display manager for Linux and macOS: arrange screens, set modes and see what is plugged in (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('ddcutil: brightness of external screens' 'kscreen: KDE Plasma' 'wlr-randr: labwc, Wayfire, river and other wlroots desktops' 'xorg-xrandr: X11 desktops')
provides=('soroi-lineup')
conflicts=('soroi-lineup')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('67560e1382b7cd58b24cd7244ac9cb1acf0a9439f113f02c8381af366175d6cf')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 lineup "$pkgdir/usr/bin/lineup"
  install -Dm644 lineup.desktop "$pkgdir/usr/share/applications/lineup.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/lineup-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/lineup.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/lineup.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/lineup-256.png "$pkgdir/usr/share/pixmaps/lineup.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
