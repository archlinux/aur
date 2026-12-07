# Maintainer: John Ingve Schjølberg <john.schjolberg@zivid.com>

pkgname=zivid-cuda
pkgver='2.19.0+b5c53d0f_1'
pkgrel=1
pkgdesc='Defining the Future of 3D Machine Vision'
arch=('x86_64')
license=('custom')
url=https://www.zivid.com

depends=(nvidia-utils)
provides=(zivid)
conflicts=(zivid zivid-opencl)
replaces=(zivid)

groups=(zivid-all)

source=(https://downloads.zivid.com/sdk/releases/2.19.0+b5c53d0f-1/u20/zivid-cuda_2.19.0+b5c53d0f-1_amd64.deb)
sha256sums=(c1657f7066b04fa6344a2a5bc5fb0fc45a106c590f02b5cbc80cffc65f8ed17b)

options=(!strip)

package() {
    bsdtar -xf data.tar.* -C "${pkgdir}"
}
