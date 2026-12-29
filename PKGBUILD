# Maintainer: tmtaxman <tmtaxman2 at gmail dot com>
# Contributor: madflow <madflow@web.de>

pkgname=omnidb-app
pkgver=2.17.0
pkgrel=2
pkgdesc="Web tool for database management, standalone desktop version (abandonware: no upstream updates or security fixes)"
arch=('x86_64')
url="https://github.com/OmniDB/OmniDB"
license=('MIT')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'bash'
  'cairo'
  'dbus'
  'expat'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libcups'
  'libgcc'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxcrypt-compat'
  'libxcursor'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxi'
  'libxrandr'
  'libxrender'
  'libxss'
  'libxtst'
  'nspr'
  'nss'
  'pango'
  'util-linux-libs'
)
options=('!strip' '!debug')

source=("$pkgname-$pkgver-LICENSE::https://raw.githubusercontent.com/OmniDB/OmniDB/$pkgver/LICENSE")
source_x86_64=("$url/releases/download/$pkgver/omnidb-app_$pkgver-debian-amd64.deb")
sha256sums=('0c7104da7b336305ab9474e7dcb67a8fbaed9464db034c13e89dc348945ece71')
sha256sums_x86_64=('4fa5c2d2a7e79b408538633031c7c0fbdc216e74d862f0c86267cf703d42aec4')

package() {
  tar xf data.tar.xz -C "$pkgdir"
  chmod 755 "$pkgdir/usr/bin/omnidb-app" 
  install -Dm644 "$pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
