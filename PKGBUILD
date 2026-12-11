# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt viewfinder binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-viewfinder-bin
_app=viewfinder
pkgver=0.5.0
pkgrel=1
pkgdesc="Screenshots and screen recordings for Hyprland: select an area, mark it up or trim the video (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'grim' 'wf-recorder' 'ffmpeg' 'wl-clipboard' 'libnotify')
optdepends=('hyprland: window rules, window picking and the fullscreen overlay')
provides=('soroi-viewfinder')
conflicts=('soroi-viewfinder')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('52f174820692e03cb6c0ca3ad6ab1a3ef6e46dec2aa9e5fe83dcbec82a7d74ff')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 viewfinder "$pkgdir/usr/bin/viewfinder"
  install -Dm644 viewfinder.desktop "$pkgdir/usr/share/applications/viewfinder.desktop"
  install -Dm644 viewfinder.shortcuts "$pkgdir/usr/share/beacon/shortcuts/viewfinder.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/viewfinder-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/viewfinder.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/viewfinder.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/viewfinder-256.png "$pkgdir/usr/share/pixmaps/viewfinder.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
