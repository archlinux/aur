# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt burrow binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-burrow-bin
_app=burrow
pkgver=0.6.0
pkgrel=1
pkgdesc="A fast, keyboard-friendly file browser for Linux, with previews and a trash (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'xdg-utils')
optdepends=('glib2: move files on other drives to their trash'
            'libarchive: extract and compress archives (bsdtar)'
            'gvfs: network shares and phones in the sidebar'
            'gvfs-mtp: Android phones'
            'gvfs-smb: Windows and NAS shares')
provides=('soroi-burrow')
conflicts=('soroi-burrow' 'burrow')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('35828336464a12a5072f68acb00e0e7b29d39e7923640d252530f0f5777e5ea0')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 burrow "$pkgdir/usr/bin/burrow"
  install -Dm644 burrow.desktop "$pkgdir/usr/share/applications/burrow.desktop"
  install -Dm644 burrow.shortcuts "$pkgdir/usr/share/beacon/shortcuts/burrow.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/burrow-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/burrow.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/burrow.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/burrow-256.png "$pkgdir/usr/share/pixmaps/burrow.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
