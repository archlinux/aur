# Maintainer: dom1torii <https://domitori.xyz>

pkgname=yasp-bin
pkgver=0.1.1
pkgrel=1 
pkgdesc='Cross-platform TUI CS2 server picker written in Go'
arch=(x86_64)
license=(MIT)
url="https://github.com/dom1torii/yet-another-server-picker"
depends=(iptables)
_archive="yet-another-server-picker_Linux_x86_64"
source=("${_archive}-${pkgver}.tar.gz::$url/releases/download/$pkgver/$_archive.tar.gz"
        "yasp.desktop"
        "icon-yasp-256.png")
sha256sums=('0b1717840128651e8a2787a24fab97f4613e3d181252e49b363e284c274b9b08'
            'SKIP'
            'SKIP')

package() {
  install -Dm755 "$srcdir/yasp" "$pkgdir/usr/bin/yasp"
  install -Dm644 "$srcdir/yasp.desktop" "$pkgdir/usr/share/applications/yasp.desktop"
  install -Dm644 "$srcdir/icon-yasp-256.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/yasp.png"
}

