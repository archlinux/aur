# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt tailor binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-tailor-bin
_app=tailor
pkgver=0.5.2
pkgrel=1
pkgdesc="Settings and appearance hub for Hyprland: themes, fonts, cursor, keyboard, touchpad, brightness, night light and default apps (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'hyprland' 'fontconfig' 'brightnessctl' 'xdg-utils')
optdepends=('hyprsunset: night light' 'qt6ct: Qt apps follow the Qt settings' 'kvantum: Kvantum themes for Qt apps' 'ddcutil: brightness of external screens')
provides=('soroi-tailor')
conflicts=('soroi-tailor' 'tailor')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('dabee0388f3cf664f6e2b9451b66672878b6e6ea72c94432b7d3ada342ce8a9b')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 tailor "$pkgdir/usr/bin/tailor"
  install -Dm644 tailor.desktop "$pkgdir/usr/share/applications/tailor.desktop"
  install -Dm644 tailor.shortcuts "$pkgdir/usr/share/beacon/shortcuts/tailor.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/tailor-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/tailor.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/tailor.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/tailor-256.png "$pkgdir/usr/share/pixmaps/tailor.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
