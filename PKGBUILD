# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt beacon binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-beacon-bin
_app=beacon
pkgver=0.7.0
pkgrel=1
pkgdesc="A fast keyboard launcher: apps, calculator, system commands and Claude, with Rosé Pine themes (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('claude-code: ask Claude from the launcher' 'wl-clipboard: copy results and clipboard history' 'noto-fonts-emoji: emoji picker' 'xdotool: paste emojis on X11')
provides=('soroi-beacon')
conflicts=('soroi-beacon' 'beacon')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('f430a34fa072f458317145497f59d92e91df8a5e3d69721ab278ffe75f55e346')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 beacon "$pkgdir/usr/bin/beacon"
  install -Dm644 beacon.desktop "$pkgdir/usr/share/applications/beacon.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/beacon-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/beacon.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/beacon.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/beacon-256.png "$pkgdir/usr/share/pixmaps/beacon.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
