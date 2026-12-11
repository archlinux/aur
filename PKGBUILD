# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt soroi-notes binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-notes-bin
_app=soroi-notes
pkgver=0.5.1
pkgrel=1
pkgdesc="Notes: pages, links, tasks and images saved on this computer, with optional Soroi sync (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-utils: open links and the Soroi sign-in in the browser'
            'zenity: pick images with the image button'
            'soroi-dayglass: show dated pages in the calendar and send reminders')
provides=('soroi-notes')
conflicts=('soroi-notes')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('38d6f446519c83e2fa9b1645c2a443f61444cece30acda89c540d440134d75e5')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 soroi-notes "$pkgdir/usr/bin/soroi-notes"
  install -Dm644 soroi-notes.desktop "$pkgdir/usr/share/applications/soroi-notes.desktop"
  install -Dm644 soroi-notes.shortcuts "$pkgdir/usr/share/beacon/shortcuts/soroi-notes.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/soroi-notes-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-notes.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-notes.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/soroi-notes-256.png "$pkgdir/usr/share/pixmaps/soroi-notes.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
