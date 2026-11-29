# Maintainer: Lian <yichengxin7@gmail.com>
pkgname=lianwall-bin
pkgver=6.0.3
pkgrel=1
pkgdesc="LianWall CLI - wallpaper playback, library and diagnostics client"
arch=('x86_64')
options=('!strip' '!debug')
url="https://github.com/Yueosa/lianwall"
license=('MIT')
depends=('lianwalld-bin>=6.0.0')
provides=("lianwall=$pkgver")
conflicts=('lianwall')
source=("https://github.com/Yueosa/lianwall/releases/download/v${pkgver}/lianwall_${pkgver}_linux_x86_64")
sha256sums=('416193eac7e653cd8d6a25a3b3c3cb0c71762dd3fa56c8fb3c83f7df6c9c5bdb')

package() {
    install -Dm755 "lianwall_${pkgver}_linux_x86_64" "$pkgdir/usr/bin/lianwall"
}
