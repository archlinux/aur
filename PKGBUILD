# Maintainer:  eltonff


pkgname=cudatext-gtk3-bin
pkgver=1.241.1.0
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
sha256sums=('3682f35d08cef7e4fe6baa9a52286468c525bd6636f28993e1d7137cba69b2f0')

package() {
    tar xvf "${srcdir}/data.tar.zst" -C "${pkgdir}/"
}
