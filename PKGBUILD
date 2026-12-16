# Maintainer:  eltonff


pkgname=cudatext-gtk3-bin
pkgver=1.242.1.5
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
sha256sums=('7319a497ca1ea2b73118b34d4a72c50e2a34ba55d36df707914282b7e856f42f')

package() {
    tar xvf "${srcdir}/data.tar.zst" -C "${pkgdir}/"
}
