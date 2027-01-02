# Maintainer: Frikilinux <frikilinux@gmail.com>

pkgname=atomdrift-scan-bin
_binary_name=atomscan
pkgver=3.5.0
pkgrel=1
pkgdesc="0-day malware detection for binaries, source & scripts (that doesn't suck)"
arch=('x86_64')
url="https://github.com/atomdrift-project/scan"
license=(Apache-2.0)
depends=(
  glibc
  libgcc
  libstdc++
)
optdepends=(
  "7zip: 7-Zip / CAB / tar archive extraction"
  "upx: UPX-packed executable detection"
  "innoextract: Inno Setup installer extraction"
  "rizin: binary disassembly and import/export analysis"
)
conflicts=(atomdrift-scan)
source=("${url}/releases/download/v${pkgver}/${_binary_name}-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('e9be669e018f7714fb6a4762a786d1144b9fcad2f685bfb919bc8c3b04210724')

package() {
  install -Dm755 ${_binary_name} "${pkgdir}/usr/bin/${_binary_name}"
}
