# Maintainer: Frikilinux <frikilinux@gmail.com>

pkgname=atomdrift-scan-bin
_binary_name=atomscan
pkgver=3.0.0_rc.4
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
source=("${url}/releases/download/v${pkgver//_/-}/${_binary_name}-${pkgver//_/-}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('7e29a3ad9ea030aacf3c6b38ad2d4de5fedb566117c108ea9856b31a61650eaf')

package() {
  install -Dm755 ${_binary_name} "${pkgdir}/usr/bin/${_binary_name}"
}
