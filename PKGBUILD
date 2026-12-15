# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt backdrop binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-backdrop-bin
_app=backdrop
pkgver=0.7.1
pkgrel=1
pkgdesc="A wallpaper manager for Wayland that changes the wallpaper with the time of day (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-utils: open the wallpaper folder')
provides=('soroi-backdrop')
conflicts=('soroi-backdrop')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('35b9be5c1f6f53e088b8e5eed76e31b90189f87cf64fff8b84061fc7ca916e76')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 backdrop "$pkgdir/usr/bin/backdrop"
  install -Dm644 backdrop.desktop "$pkgdir/usr/share/applications/backdrop.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/backdrop-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/backdrop.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/backdrop.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/backdrop-256.png "$pkgdir/usr/share/pixmaps/backdrop.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
