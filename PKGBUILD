# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt soroi-time binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-time-bin
_app=soroi-time
pkgver=0.6.0
pkgrel=1
pkgdesc="Time: a timer for your hours in the tray or menu bar, saved on this computer, with optional Soroi Time sync (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-utils: open the Soroi sign-in in the browser')
provides=('soroi-time')
conflicts=('soroi-time')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('7daee02a11ab6a198cc2a9919503e44203f3e927a650a814ea4e7f4b03323d0d')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 soroi-time "$pkgdir/usr/bin/soroi-time"
  install -Dm644 soroi-time.desktop "$pkgdir/usr/share/applications/soroi-time.desktop"
  install -Dm644 soroi-time.shortcuts "$pkgdir/usr/share/beacon/shortcuts/soroi-time.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/soroi-time-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-time.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-time.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/soroi-time-256.png "$pkgdir/usr/share/pixmaps/soroi-time.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
