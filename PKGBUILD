# Maintainer:  eltonff


pkgname=cudatext-gtk3-bin
pkgver=1.242.3.1
pkgrel=1
pkgdesc="Cross-platform text editor, written in Lazarus"
arch=('x86_64')
url="https://cudatext.github.io"
license=('MPL2')
depends=('gtk3'
         'python')
provides=('cudatext')
conflicts=('cudatext')
options=('!strip')
source=("https://sourceforge.net/projects/cudatext/files/release/${pkgver}/cudatext_${pkgver}-${pkgrel}_gtk3_amd64.deb")
sha256sums=('eefc78ff952ddb6d105777121e3f59d623f6178cf72fb5c0d0002ab97318c04f')

package() {
    tar xvf "${srcdir}/data.tar.zst" -C "${pkgdir}/"
}
