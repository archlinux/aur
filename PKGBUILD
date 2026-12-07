# Maintainer: John Ingve Schjølberg <john.schjolberg@zivid.com>

pkgname=zivid-opencl
pkgver='2.19.0+b5c53d0f_1'
pkgrel=1
pkgdesc='Defining the Future of 3D Machine Vision'
arch=('x86_64')
license=('custom')
url=https://www.zivid.com

depends=(opencl-driver)
provides=(zivid)
conflicts=(zivid zivid-cuda)
replaces=(zivid)

groups=(zivid-all)

source=(https://downloads.zivid.com/sdk/releases/2.19.0+b5c53d0f-1/u20/zivid-opencl_2.19.0+b5c53d0f-1_amd64.deb)
sha256sums=(a3a9f3aaf11cb0d0db9978c0fa42cf4cb402c79555a7993a329409c3a0aee549)

options=(!strip)

package() {
    bsdtar -xf data.tar.* -C "${pkgdir}"
}
