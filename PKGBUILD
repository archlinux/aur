# Maintainer:  eltonff


pkgname=cudatext-gtk2-bin
pkgver=1.242.1.5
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
sha256sums=('edc51986c96c0f1b22e1b9b1d236b6f3b1769dd048629f6f301edadd82580ddf')

package() {
    tar xvf "${srcdir}/data.tar.zst" -C "${pkgdir}/"
}
