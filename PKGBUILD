# Maintainer:  eltonff


pkgname=cudatext-gtk2-bin
pkgver=1.242.0.0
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
sha256sums=('129ca4a4097dc705d5637ec39ac46c63ce1bea3ec0a36ff3533d385c0510889e')

package() {
    tar xvf "${srcdir}/data.tar.zst" -C "${pkgdir}/"
}
