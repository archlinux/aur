# Maintainer: Lian <yichengxin7@gmail.com>
pkgname=lianwall-bin
pkgver=7.0.0
pkgrel=1
pkgdesc="LianWall CLI - wallpaper playback, library and diagnostics client"
arch=('x86_64')
options=('!strip' '!debug')
url="https://github.com/Yueosa/lianwall"
license=('MIT')
depends=('lianwalld-bin>=7.0.0')
provides=("lianwall=$pkgver")
conflicts=('lianwall')
source=("https://github.com/Yueosa/lianwall/releases/download/v${pkgver}/lianwall_${pkgver}_linux_x86_64")
sha256sums=('dbf54e35fe2898f79a28fce65aedceec4aa5fabba76fabd07c744cd302cb5761')

package() {
    install -Dm755 "lianwall_${pkgver}_linux_x86_64" "$pkgdir/usr/bin/lianwall"
}
