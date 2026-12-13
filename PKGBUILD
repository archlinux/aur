# Maintainer:  eltonff


pkgname=cudatext-gtk3-bin
pkgver=1.242.0.0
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
sha256sums=('d54fe5fd8a5e06b00d00ab4f73f08a6a946413469cd3570dae109121739acd2f')

package() {
    tar xvf "${srcdir}/data.tar.zst" -C "${pkgdir}/"
}
