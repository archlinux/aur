# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=configarr-bin
pkgver=1.43.1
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
sha256sums_x86_64=('ada92e4c686f2c65dfb1c6535a357a08cb7c14ec19991a7c058afe043729f194')
sha256sums_aarch64=('49a5e7e370656232d130309a0858aa7574a9bea2280969dd1e44a4f60683649b')

package() {
  install -Dm755 "configarr" "${pkgdir}/usr/bin/configarr"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
