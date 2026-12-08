# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=prom-scrape-analyzer-bin
pkgver=0.8.0
pkgrel=1
pkgdesc="Inspect Prometheus scrape endpoints, including protobuf ones"
arch=('x86_64' 'aarch64')
url="https://github.com/pedro-stanaka/prom-scrape-analyzer"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/pedro-stanaka/prom-scrape-analyzer/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/prom-scrape-analyzer-v${pkgver}-linux-amd64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/prom-scrape-analyzer-v${pkgver}-linux-arm64.zip")
sha256sums=('0553128f0ce80a470032026ccf7d57a87616f88dcc28f3443a4becfe1fb16917')
sha256sums_x86_64=('4a8b17e997a5113ef88e16d66241a2195c44701513cf7b3e48af88b762a92c5a')
sha256sums_aarch64=('6736f950a45f285ea5d76fdf88c8f6f02abf37f7fa4032a41670a879b9e58af9')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="release-linux-amd64" ;;
    aarch64) _dir="release-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/prom-scrape-analyzer" "${pkgdir}/usr/bin/prom-scrape-analyzer"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
