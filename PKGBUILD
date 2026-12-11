# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt mailroom binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-mailroom-bin
_app=mailroom
pkgver=0.4.1
pkgrel=1
pkgdesc="Catches the mail your local apps send over SMTP, like Mailpit, so you can read it instead of sending it, with Rosé Pine themes (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'fontconfig')
optdepends=('xdg-utils: open mail and attachments in the browser')
provides=('soroi-mailroom')
conflicts=('soroi-mailroom')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('68ec6200908f95924bef027f9c9e3983bf00b917d4593bb0b5f5ddc4b6826855')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 mailroom "$pkgdir/usr/bin/mailroom"
  install -Dm644 mailroom.desktop "$pkgdir/usr/share/applications/mailroom.desktop"
  install -Dm644 mailroom.shortcuts "$pkgdir/usr/share/beacon/shortcuts/mailroom.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/mailroom-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/mailroom.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/mailroom.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/mailroom-256.png "$pkgdir/usr/share/pixmaps/mailroom.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
