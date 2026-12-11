# Maintainer: bombeuler <bombeuler@foxmail.com>
pkgname=zeroclaw-desktop-bin
pkgver=0.9.0
pkgrel=1
pkgdesc="ZeroClaw Desktop - Tauri-powered system tray app"
arch=('x86_64')
url="https://github.com/zeroclaw-labs/zeroclaw"
license=('Apache-2.0' 'MIT')
# The desktop app launches the system zeroclaw CLI as its sidecar. This package
# never installs /usr/bin/zeroclaw; it only declares the dependency.
depends=('zeroclaw>=0.9.0' 'gtk3' 'webkit2gtk-4.1' 'libsoup3' 'libayatana-appindicator' 'hicolor-icon-theme')
provides=('zeroclaw-desktop')
conflicts=('zeroclaw-desktop')
makedepends=('libarchive')
options=('!strip' '!debug')
source=(
  "https://github.com/zeroclaw-labs/zeroclaw/releases/download/v${pkgver}/ZeroClaw-linux-amd64.deb"
  "LICENSE-MIT::https://raw.githubusercontent.com/zeroclaw-labs/zeroclaw/v${pkgver}/LICENSE-MIT"
  "LICENSE-APACHE::https://raw.githubusercontent.com/zeroclaw-labs/zeroclaw/v${pkgver}/LICENSE-APACHE"
)
sha256sums=(
  'f77837f24fbb9c05d349599975730a7987e3312b510312cf5c98538b2230071d'
  '69ad6d0b3c96424e823dd77c3625682fefbf7cc2871a624fa38f5d762c4bcc94'
  '62c7a1e35f56406896d7aa7ca52d0cc0d272ac022b5d2796e7d6905db8a3636a'
)

package() {
  local debdir="$srcdir/deb"
  install -d "$debdir"
  bsdtar -xf "$srcdir/ZeroClaw-linux-amd64.deb" -C "$debdir"
  tar -xzf "$debdir/data.tar.gz" -C "$debdir"

  # The bundled zeroclaw CLI is intentionally not installed: the package
  # depends on the system `zeroclaw` package instead, so /usr/bin/zeroclaw
  # stays owned by pacman and is never overwritten here.
  install -Dm755 "$debdir/usr/bin/zeroclaw-desktop" "$pkgdir/usr/bin/zeroclaw-desktop"

  install -Dm644 "$debdir/usr/share/applications/ZeroClaw.desktop" "$pkgdir/usr/share/applications/zeroclaw-desktop.desktop"
  sed -i 's/^Categories=.*/Categories=Utility;/' "$pkgdir/usr/share/applications/zeroclaw-desktop.desktop"

  install -Dm644 "$debdir/usr/share/icons/hicolor/32x32/apps/zeroclaw-desktop.png" "$pkgdir/usr/share/icons/hicolor/32x32/apps/zeroclaw-desktop.png"
  install -Dm644 "$debdir/usr/share/icons/hicolor/128x128/apps/zeroclaw-desktop.png" "$pkgdir/usr/share/icons/hicolor/128x128/apps/zeroclaw-desktop.png"

  install -Dm644 "$srcdir/LICENSE-MIT" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 "$srcdir/LICENSE-APACHE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
}
