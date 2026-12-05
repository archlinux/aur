# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nginx-build-bin
pkgver=0.16.35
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
sha256sums_x86_64=('34c75cf58f02a178032108dbaed6e2ddc79b81c5e0592427f84536c975e5b2aa')
sha256sums_aarch64=('6f3904c49798e7d1f6846de674b2980bcabf54265cd644b642e72fa532345403')

package() {
  install -Dm755 "nginx-build" "${pkgdir}/usr/bin/nginx-build"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
