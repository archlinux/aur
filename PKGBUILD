# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt soroi-dispatch binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-dispatch-bin
_app=soroi-dispatch
pkgver=0.1.0
pkgrel=1
pkgdesc="Dispatch: a keyboard-only kanban board for Claude Code tasks that shows what each one needs from you (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('libnotify: desktop notifications when a task needs you')
provides=('soroi-dispatch')
conflicts=('soroi-dispatch')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('95b67c9fc2126f9acd23c6acedb0d1c5d2011bdce2ce0929527bb17d92fcb73b')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 soroi-dispatch "$pkgdir/usr/bin/soroi-dispatch"
  install -Dm644 soroi-dispatch.desktop "$pkgdir/usr/share/applications/soroi-dispatch.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/soroi-dispatch-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-dispatch.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-dispatch.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/soroi-dispatch-256.png "$pkgdir/usr/share/pixmaps/soroi-dispatch.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
