# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt headroom binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-headroom-bin
_app=headroom
pkgver=0.5.1
pkgrel=1
pkgdesc="See what fills your disks: a sunburst of folders and files, like Filelight (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('glib2: move files to the trash' 'xdg-utils: open folders in the file manager')
provides=('soroi-headroom')
conflicts=('soroi-headroom' 'headroom')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('090bd1f07892debf97b37e04828f0417685a41776570e8e74fc324e77d02b20a')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 headroom "$pkgdir/usr/bin/headroom"
  install -Dm644 headroom.desktop "$pkgdir/usr/share/applications/headroom.desktop"
  install -Dm644 headroom.shortcuts "$pkgdir/usr/share/beacon/shortcuts/headroom.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/headroom-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/headroom.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/headroom.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/headroom-256.png "$pkgdir/usr/share/pixmaps/headroom.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
