# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=docker-gen-bin
pkgver=0.18.1
pkgrel=1
pkgdesc="Generate files from docker container meta-data"
arch=('x86_64' 'aarch64')
url="https://github.com/nginx-proxy/docker-gen"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/nginx-proxy/docker-gen/${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/docker-gen-linux-amd64-${pkgver}.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/docker-gen-linux-arm64-${pkgver}.tar.gz")
sha256sums=('cb50f4c87f6871ae53442a66a47ab5d8914c5b53a7f83738839b53fa55c6c66b')
sha256sums_x86_64=('fe8d770553ac3ef096e76be02dad14ac5ef42a56e58722000cbcc17d7b1ca209')
sha256sums_aarch64=('a700094197fa55fcba151e06f0b54c0445bdfb203b564e15587f95a99aa98faa')

package() {
  install -Dm755 "docker-gen" "${pkgdir}/usr/bin/docker-gen"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
