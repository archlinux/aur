# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=lexe-bin
pkgver=0.1.14
pkgrel=1
pkgdesc="Node.js-compatible runtime built on QuickJS"
arch=('x86_64' 'aarch64')
url="https://github.com/Ray-D-Song/lexe"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/Ray-D-Song/lexe/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/lexe-linux-x64-musl")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/lexe-linux-arm64-musl")
sha256sums=('58d1e17ffe5109a7ae296caafcadfdbe6a7d176f0bc4ab01e12a689b0499d8bd')
sha256sums_x86_64=('b8bf57e0c9613d5068d8152c73707154184e2e5152c099de860ffa7d80a993e1')
sha256sums_aarch64=('6eb86c371aa00d8df967573d1739b28439192a4659ac8186caec77ff6845a94d')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/lexe"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
