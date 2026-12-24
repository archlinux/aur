# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=configarr-bin
pkgver=1.44.1
pkgrel=1
pkgdesc="Sync TRaSH Guides and custom configs with Sonarr and Radarr"
arch=('x86_64' 'aarch64')
url="https://github.com/raydak-labs/configarr"
license=('AGPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/raydak-labs/configarr/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/configarr-linux-x64.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/configarr-linux-arm64.tar.xz")
sha256sums=('3c2c95ba9cd306762be1d3636575c0051b076831d197d9d3be9d1000c622025d')
sha256sums_x86_64=('8b7763a0a135ecf9a36885b46690809439a35926513c57de4faa6c385ceec411')
sha256sums_aarch64=('db027451c145762400adca461497515a84909420fadb25c032bf854492b4ef20')

package() {
  install -Dm755 "configarr" "${pkgdir}/usr/bin/configarr"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
