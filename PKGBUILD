# Maintainer: Patrick Haun

pkgname=querymoon-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="Database client with an embedded Neovim"
arch=('x86_64')
url="https://github.com/bomgar/querymoon"
license=('Apache-2.0')
depends=('webkit2gtk-4.1' 'gtk3' 'neovim>=0.13')
provides=('querymoon')
conflicts=('querymoon')
options=('!debug' '!strip')
source=("querymoon_0.6.0_amd64.deb::$url/releases/download/v0.6.0/querymoon_0.6.0_amd64.deb")
sha256sums=('6696dac8cebfcda5679e276ee0bb199d3487e2870f15d417076a64e824bf40b7')

package() {
  bsdtar -xf data.tar.gz -C "$pkgdir"
}
