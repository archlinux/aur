# Maintainer: Edward Quintero

pkgname=kelvin-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="PCB editor for KiCad 10 projects (prebuilt beta release)"
arch=('x86_64')
url="https://trykelvin.app/"
license=('GPL-3.0-or-later' 'CC-BY-SA-4.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'vulkan-icd-loader' 'wayland' 'libx11' 'libxcb'
         'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'hicolor-icon-theme')
optdepends=('ngspice: circuit simulation'
            'unixodbc: database symbol libraries'
            'libspnav: SpaceMouse support')
provides=('kelvin')
conflicts=('kelvin')
options=('!strip')
# Upstream replaced the 0.2.0 assets on 2026-12-17 (built from 4a1a8266d).
_commit=4a1a8266d78a20a2eeaad5265809a16bda92b2cb
source=("kelvin-$pkgver-${_commit::9}.tar.xz::https://github.com/hridaya423/kelvin/releases/download/v$pkgver/Kelvin-linux-x86_64.tar.xz"
        "kelvin-${_commit::9}.svg::https://raw.githubusercontent.com/hridaya423/kelvin/$_commit/assets/icon.svg"
        'kelvin.desktop')
sha256sums=('2c33e8c4a2263b745634e0ce9a2c229561ed8f1e17b90c9ca5c92b34b4ff990c'
            '9ed69ed0c434fe6a063385474c33bd5225225c7216336ad9657314fd252d27f6'
            '984f191fec7ed1d7cdca3e5014cb6598d92dfb1c703db861e883d572d339bdbe')

package() {
  install -dm755 "$pkgdir/opt/kelvin" "$pkgdir/usr/bin"
  cp -r --no-preserve=ownership,mode Kelvin/bin Kelvin/share "$pkgdir/opt/kelvin/"
  chmod 755 "$pkgdir/opt/kelvin/bin/"{kelvin,kelvin-app}

  ln -s /opt/kelvin/bin/kelvin "$pkgdir/usr/bin/kelvin"
  ln -s /opt/kelvin/bin/kelvin-app "$pkgdir/usr/bin/kelvin-app"

  install -Dm644 kelvin.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 "kelvin-${_commit::9}.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/kelvin.svg"
  install -Dm644 Kelvin/share/doc/kelvin/licenses/* -t "$pkgdir/usr/share/licenses/$pkgname/"
}
