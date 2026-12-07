# Maintainer: John Ingve Schjølberg <john.schjolberg@zivid.com>

pkgname=zivid-genicam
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

source=(https://downloads.zivid.com/sdk/releases/2.19.0+b5c53d0f-1/u20/zivid-genicam_2.19.0+b5c53d0f-1_amd64.deb)
sha256sums=(a1c00926c7434679a800e74a6eaee28a613299654227186187006d8514c193ca)

options=(!strip)

package() {
    bsdtar -xf data.tar.* -C "${pkgdir}"
}
