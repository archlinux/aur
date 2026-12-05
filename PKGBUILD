# Maintainer: funnes <git at funnes dot dev>

pkgname=nrfutil
pkgver=9.0.0 
pkgrel=1
pkgdesc="unified command line utility for Nordic products"
arch=("x86_64")
url="https://www.nordicsemi.com/Products/Development-tools/nRF-Util"
license=("custom")
optdepends=("jlink-software-and-documentation: for some commands (e.g. device)")
source=("https://files.nordicsemi.com/ui/api/v1/download?repoKey=swtools&path=external/nrfutil/packages/nrfutil/nrfutil-${arch}-unknown-linux-gnu-${pkgver}.tar.gz")
sha256sums=("595af1971b7de11045680b587336ee39a94b5288a91d0c6ab47ca52ba2b0f18e")

package() {
  cd "${srcdir}/nrfutil-${arch}-unknown-linux-gnu-${pkgver}/data/"
  install -Dm755 bin/nrfutil "${pkgdir}/usr/bin/nrfutil"
}
