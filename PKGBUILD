# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nginx-build-bin
pkgver=0.16.36
pkgrel=1
pkgdesc="Seamless nginx builder"
arch=('x86_64' 'aarch64')
url="https://github.com/cubicdaiya/nginx-build"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/nginx-build-linux-amd64-${pkgver}.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/nginx-build-linux-arm64-${pkgver}.tar.gz")
sha256sums_x86_64=('765f2385c79ed9e824fe9d65bd776fbfad28c5c8729bc1c6d68a8f0e9be059ae')
sha256sums_aarch64=('1207f49f7547c1dc0442f7b618c32147548fdd5d6fe37e7bf5cb94b0e591b8d6')

package() {
  install -Dm755 "nginx-build" "${pkgdir}/usr/bin/nginx-build"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
