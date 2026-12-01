# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sablier-bin
pkgver=1.22.1
pkgrel=1
pkgdesc="Start your containers on demand, shut them down automatically when there's no activity"
arch=('x86_64' 'aarch64')
url="https://github.com/sablierapp/sablier"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/sablier-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/sablier-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('572d32d7374b0a75cc8449dea93871349900d528f1e8cf49abedfecdae757632')
sha256sums_aarch64=('e8918240f85bec7cbb230a941a8937e33c3641cf18e8bb24f4927788e2cbc842')

package() {
  install -Dm755 "sablier" "${pkgdir}/usr/bin/sablier"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
