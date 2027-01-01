# Maintainer: t4t5 <t4t5@hey.com>
pkgname=rencal-bin
pkgver=0.11.1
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
sha256sums_x86_64=('883b20665f4ff299b9ec6e3225bb93a158562e514350a94cc21f3392d1649b22')
sha256sums_aarch64=('39d2776476a96d666a9ebc819e7c4d9b4d49a06d8a487a539ae580480d3f80eb')

package() {
    cd "$srcdir"
    bsdtar --no-same-owner -xf "rencal-$pkgver.deb"
    bsdtar --no-same-owner -xf data.tar.gz -C "$pkgdir/"
}
