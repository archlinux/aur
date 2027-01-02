# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pg2b3dm-bin
pkgver=2.29.0
pkgrel=1
pkgdesc="Create 3D Tiles from PostGIS geometries"
arch=('x86_64' 'aarch64')
url="https://github.com/Geodan/pg2b3dm"
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++' 'zlib')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/Geodan/pg2b3dm/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/pg2b3dm-linux-x64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/pg2b3dm-linux-arm64.zip")
sha256sums=('032ade9aa83fec8725a4163b1381243ab67fab43f799409e9c40cec300bc0977')
sha256sums_x86_64=('f60870092775c52e9277e0a91fe5e3b5c89a9b29ae4c1fbc83d5db780ec4d9f8')
sha256sums_aarch64=('df46ab13da629a221ad2d9f92a59092eec733dd787570bb1e6d472e3c3f2f7a4')

package() {
  install -Dm755 "pg2b3dm" "${pkgdir}/usr/bin/pg2b3dm"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
