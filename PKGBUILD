# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt soroi-split binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-split-bin
_app=soroi-split
pkgver=0.1.1
pkgrel=1
pkgdesc="Split: shared expenses and balances from Soroi Split, offline too (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-utils: open the Soroi sign-in in the browser'
            'zenity: save the CSV export')
provides=('soroi-split')
conflicts=('soroi-split')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('871991ec770d7e557b60f95ec131c47b07dbeb2804869daeb04126e0479eaf8f')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 soroi-split "$pkgdir/usr/bin/soroi-split"
  install -Dm644 soroi-split.desktop "$pkgdir/usr/share/applications/soroi-split.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/soroi-split-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-split.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-split.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/soroi-split-256.png "$pkgdir/usr/share/pixmaps/soroi-split.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
