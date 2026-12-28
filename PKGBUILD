# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt roundtrip binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-roundtrip-bin
_app=roundtrip
pkgver=0.1.0
pkgrel=1
pkgdesc="See a project's HTTP API: endpoints, inputs to try and flows, kept up to date by your AI agent (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('git: one project for all worktrees of a repository')
provides=('soroi-roundtrip')
conflicts=('soroi-roundtrip')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('6f02fafa02560050a09cbf826e0ed7e56025c463b3f000cdbf4bc8dfc69e17c4')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 roundtrip "$pkgdir/usr/bin/roundtrip"
  install -Dm644 roundtrip.desktop "$pkgdir/usr/share/applications/roundtrip.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/roundtrip-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/roundtrip.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/roundtrip.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/roundtrip-256.png "$pkgdir/usr/share/pixmaps/roundtrip.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
