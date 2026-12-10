# Maintainer:  eltonff


pkgname=cudatext-gtk2-bin
pkgver=1.241.1.0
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
sha256sums=('9c0b7843d7e34d0b1dcfd891158e49996496c6544755d8a60196ef25b95ac805')

package() {
    tar xvf "${srcdir}/data.tar.zst" -C "${pkgdir}/"
}
