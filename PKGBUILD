# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt rove binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-rove-bin
_app=rove
pkgver=0.10.0
pkgrel=1
_cef=158.0.7-1
pkgdesc="Chromium browser that blocks ads and cookie banners, and that AI apps can use over MCP (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('alsa-lib' 'at-spi2-core' 'dbus' 'expat' 'fontconfig' 'gcc-libs' 'glib2' 'glibc' 'hicolor-icon-theme' 'libpulse'
  'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon' 'libxrandr' 'mesa' 'nspr' 'nss'
  'systemd-libs')
provides=('soroi-rove')
conflicts=('soroi-rove')
options=('!debug' '!strip')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz"
  "$url/releases/download/rove-cef-$_cef/rove-cef-$_cef-x86_64.tar.xz")
sha256sums_x86_64=('c68d1c26d866f2bb3e75988f419f0844acaeb971c04799d2edef6c21db7783aa'
                   '6378c4cb778a9af46384bfb98e373c8e3147c4e1789c5ad4d731750fcb917d00')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 rove "$pkgdir/usr/bin/rove"
  install -d "$pkgdir/usr/lib/rove"
  cp -r "$srcdir/rove-cef/." "$pkgdir/usr/lib/rove/"
  chmod 4755 "$pkgdir/usr/lib/rove/chrome-sandbox"
  install -Dm644 rove.desktop "$pkgdir/usr/share/applications/rove.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/rove-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/rove.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/rove.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/rove-256.png "$pkgdir/usr/share/pixmaps/rove.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
