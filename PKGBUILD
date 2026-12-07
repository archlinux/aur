# Maintainer: John Ingve Schjølberg <john.schjolberg@zivid.com>

pkgname=zivid-studio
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

source=(https://downloads.zivid.com/sdk/releases/2.19.0+b5c53d0f-1/u20/zivid-studio_2.19.0+b5c53d0f-1_amd64.deb)
sha256sums=(96bff4ba7972891e196c5cbbe781637fefe56df9130e2d3acec449a46b1896cb)

options=(!strip)

package() {
    bsdtar -xf data.tar.* -C "${pkgdir}"
}
