# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt gangway binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-gangway-bin
_app=gangway
pkgver=0.2.0
pkgrel=1
pkgdesc="Your SSH hosts in one window: find one, see if it answers, and connect, with a built-in SSH client and Rosé Pine themes (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('openssh: connect with ssh instead of the built-in client' 'tailscale: list Tailscale peers' 'avahi: list SSH servers on the local network')
provides=('soroi-gangway')
conflicts=('soroi-gangway')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('2a1d3fd78eb837402ebbfe7a53349354729124e9e619ec69cb2d8ce8b0f75a63')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 gangway "$pkgdir/usr/bin/gangway"
  install -Dm644 gangway.desktop "$pkgdir/usr/share/applications/gangway.desktop"
  install -Dm644 gangway.shortcuts "$pkgdir/usr/share/beacon/shortcuts/gangway.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/gangway-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/gangway.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/gangway.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/gangway-256.png "$pkgdir/usr/share/pixmaps/gangway.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
