# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt pinhole binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-pinhole-bin
_app=pinhole
pkgver=0.5.0
pkgrel=1
pkgdesc="A fast image viewer: zoom, filmstrip, photo details and slideshows (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('wl-clipboard: copy images' 'glib2: move images to the trash' 'xdg-utils: show the folder and open map links')
provides=('soroi-pinhole')
conflicts=('soroi-pinhole')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('bbe843a1a70bf8e5dfb14a36c1387c98616dc5d1e6ab2e20bfafdee0092f35eb')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 pinhole "$pkgdir/usr/bin/pinhole"
  install -Dm644 pinhole.desktop "$pkgdir/usr/share/applications/pinhole.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/pinhole-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/pinhole.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/pinhole.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/pinhole-256.png "$pkgdir/usr/share/pixmaps/pinhole.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
