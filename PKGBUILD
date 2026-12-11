# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt manifest binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-manifest-bin
_app=manifest
pkgver=0.4.1
pkgrel=1
pkgdesc="A clean device manager: every piece of hardware, its driver and live state, with Rosé Pine themes (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'hwdata' 'udisks2')
provides=('soroi-manifest')
conflicts=('soroi-manifest')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('9a0de9e1343ad4de24f8a5461cd65d6b236117a1124e47f32a718748c8971055')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 manifest "$pkgdir/usr/bin/manifest"
  install -Dm644 manifest.desktop "$pkgdir/usr/share/applications/manifest.desktop"
  install -Dm644 manifest.shortcuts "$pkgdir/usr/share/beacon/shortcuts/manifest.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/manifest-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/manifest.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/manifest.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/manifest-256.png "$pkgdir/usr/share/pixmaps/manifest.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
