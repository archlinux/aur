# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt soroi-secrets binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-secrets-bin
_app=soroi-secrets
pkgver=0.4.0
pkgrel=1
pkgdesc="Secrets: end-to-end encrypted password manager with fill on request and secret:// for commands (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdotool: type into X11 windows')
provides=('soroi-secrets')
conflicts=('soroi-secrets')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('2dc0b20f680323524e8e9c44f25baa4c8de87dc7b2931445690e41737dd2cf60')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 soroi-secrets "$pkgdir/usr/bin/soroi-secrets"
  install -Dm644 soroi-secrets.desktop "$pkgdir/usr/share/applications/soroi-secrets.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/soroi-secrets-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-secrets.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-secrets.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/soroi-secrets-256.png "$pkgdir/usr/share/pixmaps/soroi-secrets.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -dm755 "$pkgdir/usr/share/soroi-secrets"
  cp -r extension "$pkgdir/usr/share/soroi-secrets/extension"
}
