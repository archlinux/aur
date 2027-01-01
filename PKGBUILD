# Maintainer: t4t5 <t4t5@hey.com>
pkgname=rencal-bin
pkgver=0.11.0
pkgrel=1
pkgdesc="A calendar for Omarchy"
arch=('x86_64' 'aarch64')
url="https://github.com/t4t5/rencal"
license=('MIT')
depends=('gtk4>=4.14' 'libnotify' 'xdg-utils')
provides=('rencal')
conflicts=('rencal')
options=('!debug' '!strip')
source_x86_64=("rencal-$pkgver.deb::https://github.com/t4t5/rencal/releases/download/v$pkgver/renCal_${pkgver}_amd64.deb")
source_aarch64=("rencal-$pkgver.deb::https://github.com/t4t5/rencal/releases/download/v$pkgver/renCal_${pkgver}_arm64.deb")
sha256sums_x86_64=('be37af908f24f63ba38302971157ee3e513ff5ea3bda6fad6196329daea80f70')
sha256sums_aarch64=('eba3deff65beecf59ca0ff75df9bf6487e0534b790850537b8ab7b5048a0463d')

package() {
    cd "$srcdir"
    bsdtar --no-same-owner -xf "rencal-$pkgver.deb"
    bsdtar --no-same-owner -xf data.tar.gz -C "$pkgdir/"
}
