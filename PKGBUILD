# Maintainer:  eltonff


pkgname=cudatext-gtk2-bin
pkgver=1.242.3.1
pkgrel=1
pkgdesc="Cross-platform text editor, written in Lazarus"
arch=('x86_64')
url="https://cudatext.github.io"
license=('MPL2')
depends=('gtk2'
         'python')
provides=('cudatext')
conflicts=('cudatext')
options=('!strip')
source=("https://sourceforge.net/projects/cudatext/files/release/${pkgver}/cudatext_${pkgver}-${pkgrel}_gtk2_amd64.deb")
sha256sums=('ab19cf0bfd3fc2e8881a68aef05ad5571d2b8b963e31ea36abab5de1d2ba8569')

package() {
    tar xvf "${srcdir}/data.tar.zst" -C "${pkgdir}/"
}
