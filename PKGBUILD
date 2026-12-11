# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt tether binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-tether-bin
_app=tether
pkgver=0.1.1
pkgrel=1
pkgdesc="A fast GPU terminal: tabs, splits, Kitty keyboard and graphics, Kitty-style config (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'vulkan-icd-loader')
optdepends=('kitty-terminfo: TERM=xterm-kitty, so programs know every Kitty feature' 'xdg-utils: open links and files' 'less: open the last output in a pager')
provides=('soroi-tether')
conflicts=('soroi-tether')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('4d5fbf6572affc0ed92f73493ad3c501f5b884a912338f7993d5bb278ccee3e9')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 tether "$pkgdir/usr/bin/tether"
  install -Dm644 tether.desktop "$pkgdir/usr/share/applications/tether.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/tether-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/tether.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/tether.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/tether-256.png "$pkgdir/usr/share/pixmaps/tether.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
