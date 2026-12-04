# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt soroi-sheets binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-sheets-bin
_app=soroi-sheets
pkgver=0.1.0
pkgrel=1
pkgdesc="Sheets: spreadsheets with formulas and tabs on this computer, with optional Soroi sync (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-utils: open the Soroi sign-in in the browser'
            'zenity: open and save CSV files')
provides=('soroi-sheets')
conflicts=('soroi-sheets')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('dbafeae937888d6253ee1cbe246f54f7f9aaae3e05c2e8aa16cd432e4e1893f1')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 soroi-sheets "$pkgdir/usr/bin/soroi-sheets"
  install -Dm644 soroi-sheets.desktop "$pkgdir/usr/share/applications/soroi-sheets.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/soroi-sheets-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-sheets.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-sheets.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/soroi-sheets-256.png "$pkgdir/usr/share/pixmaps/soroi-sheets.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
