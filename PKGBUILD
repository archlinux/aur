# Maintainer: Patrick Haun

pkgname=querymoon-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="Database client with an embedded Neovim"
arch=('x86_64')
url="https://github.com/bomgar/querymoon"
license=('Apache-2.0')
depends=('webkit2gtk-4.1' 'gtk3' 'neovim>=0.13')
provides=('querymoon')
conflicts=('querymoon')
options=('!debug' '!strip')
source=("querymoon_0.5.0_amd64.deb::$url/releases/download/v0.5.0/querymoon_0.5.0_amd64.deb")
sha256sums=('cbfa0aca645200db4cf9cbf425a8371f3f3c7cb027ddb2b2646eeb8614268302')

package() {
  bsdtar -xf data.tar.gz -C "$pkgdir"
}
