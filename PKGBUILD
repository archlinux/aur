# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt soroi-chat binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-chat-bin
_app=soroi-chat
pkgver=0.2.0
pkgrel=1
pkgdesc="Chat: personal chats and channels of all your Soroi workspaces, live in a native window (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-utils: open links, files and the Soroi sign-in'
            'zenity: pick files with the attach button')
provides=('soroi-chat')
conflicts=('soroi-chat')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('f35955866172d23d388ea58cfc49b9e01eb4bf26d92b8dbf4692ad9324f56348')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 soroi-chat "$pkgdir/usr/bin/soroi-chat"
  install -Dm644 soroi-chat.desktop "$pkgdir/usr/share/applications/soroi-chat.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/soroi-chat-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-chat.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-chat.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/soroi-chat-256.png "$pkgdir/usr/share/pixmaps/soroi-chat.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
