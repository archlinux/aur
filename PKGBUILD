# Maintainer: Sami Ben Romdhane <beromdhane@gmail.com>
#
# Prebuilt package. The tarball is produced by packaging/build-release-bin.sh
# and attached to the GitHub release.

_pkgname=daizy-browser
_upstream="https://github.com/samibr/daizy"

pkgname=daizy-browser-bin
pkgver=0.1.1
pkgrel=1
pkgdesc="Minimal, privacy-focused Chromium browser (CEF + GTK, prebuilt binary)"
arch=('x86_64')
url="$_upstream"
license=('MIT')
depends=('gtk3' 'nss' 'alsa-lib' 'libxss' 'libxtst' 'xdg-utils' 'libdrm' 'mesa')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
install="$pkgname.install"
options=('!strip' '!debug')

_asset="daizy-browser-$pkgver-x86_64-linux.tar.gz"
source=("$_asset::$_upstream/releases/download/v$pkgver/$_asset")
sha256sums=('6eb40becfa7bd4a28afcab801ed398cc4bd0fd68d035275eb2fe0270a5f9cd13')

package() {
  cd "$srcdir/daizy-browser-$pkgver-x86_64-linux"

  install -dm755 "$pkgdir/usr/bin" "$pkgdir/usr/lib/daizy-browser" "$pkgdir/usr/share/applications" "$pkgdir/usr/share/icons/hicolor/256x256/apps" "$pkgdir/usr/share/licenses/$pkgname" "$pkgdir/usr/share/doc/$pkgname"

  cp -a bin/daizy-browser "$pkgdir/usr/lib/daizy-browser/daizy-browser"
  cp -a cef "$pkgdir/usr/lib/daizy-browser/cef"

  # Chromium sandbox helper must be setuid root (packaged mode 4755).
  if [[ -f "$pkgdir/usr/lib/daizy-browser/cef/chrome-sandbox" ]]; then
    chmod 4755 "$pkgdir/usr/lib/daizy-browser/cef/chrome-sandbox"
  fi

  cat > "$pkgdir/usr/bin/daizy-browser" << 'LAUNCH'
#!/usr/bin/env bash
set -e
HERE=/usr/lib/daizy-browser
export LD_LIBRARY_PATH="$HERE/cef${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export CEF_PATH="$HERE/cef"
exec "$HERE/daizy-browser" "$@"
LAUNCH
  chmod 755 "$pkgdir/usr/bin/daizy-browser"

  install -Dm644 daizy.desktop "$pkgdir/usr/share/applications/daizy-browser.desktop"
  install -Dm644 daizy.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/daizy.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
