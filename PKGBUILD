# Maintainer: John Ingve Schjølberg <john.schjolberg@zivid.com>

pkgname=zivid-tools
pkgver='2.19.0+b5c53d0f_1'
pkgrel=1
pkgdesc='Defining the Future of 3D Machine Vision'
arch=('x86_64')
license=('custom')
url=https://www.zivid.com

depends=(zivid)
provides=()
conflicts=()
replaces=()

groups=(zivid-all)

source=(https://downloads.zivid.com/sdk/releases/2.19.0+b5c53d0f-1/u20/zivid-tools_2.19.0+b5c53d0f-1_amd64.deb)
sha256sums=(6b2cf7973b407c0b23ec7453323e89898e102777b61ec31af5f136e8d62bc2b6)

options=(!strip)

package() {
    bsdtar -xf data.tar.* -C "${pkgdir}"
}
