# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt soroi-photos binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-photos-bin
_app=soroi-photos
pkgver=0.2.0
pkgrel=1
pkgdesc="Photos: backs up photo folders on this computer to Soroi Photos, from the tray or menu bar (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-utils: open the Soroi sign-in in the browser' 'zenity: pick folders in a dialog')
provides=('soroi-photos')
conflicts=('soroi-photos')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('690ba80eab2f78ab5aed3b855da9fa32b2bd0ad5a49b9412ff3bb6bddef7e0fe')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 soroi-photos "$pkgdir/usr/bin/soroi-photos"
  install -Dm644 soroi-photos.desktop "$pkgdir/usr/share/applications/soroi-photos.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/soroi-photos-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-photos.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-photos.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/soroi-photos-256.png "$pkgdir/usr/share/pixmaps/soroi-photos.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
