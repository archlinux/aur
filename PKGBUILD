# Maintainer: Patrick Haun

pkgname=querymoon-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Database client with an embedded Neovim"
arch=('x86_64')
url="https://github.com/bomgar/querymoon"
license=('Apache-2.0')
depends=('webkit2gtk-4.1' 'gtk3' 'neovim>=0.13')
provides=('querymoon')
conflicts=('querymoon')
options=('!debug' '!strip')
source=("querymoon_0.4.0_amd64.deb::$url/releases/download/v0.4.0/querymoon_0.4.0_amd64.deb")
sha256sums=('7499d8b63c450708fe98a0d1904bb815195bd06012ba742d469cf7f0d4f82188')

package() {
  bsdtar -xf data.tar.gz -C "$pkgdir"
}
