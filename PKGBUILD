# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt lookout binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-lookout-bin
_app=lookout
pkgver=0.5.1
pkgrel=1
pkgdesc="A fast, good-looking system monitor with Rosé Pine themes, an htop replacement with a GUI (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
provides=('soroi-lookout')
conflicts=('soroi-lookout' 'lookout')
replaces=('lookout-bin')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('23aa3aca6f9498337bede2e53c12ba991ae6afd3e1abf5e00b20edcbfbcc5479')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 lookout "$pkgdir/usr/bin/lookout"
  install -Dm644 lookout.desktop "$pkgdir/usr/share/applications/lookout.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/lookout-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/lookout.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/lookout.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/lookout-256.png "$pkgdir/usr/share/pixmaps/lookout.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
