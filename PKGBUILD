# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=san-bin
pkgver=1.25.9
pkgrel=1
pkgdesc="Terminal agent runtime"
arch=('x86_64' 'aarch64')
url="https://github.com/genai-io/san"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/genai-io/san/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/san_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/san_linux_arm64.tar.gz")
sha256sums=('8752fcd1c04252a936db90c4285ec655d790c45f790ec6e5766927d052c9912b')
sha256sums_x86_64=('aa57c62a45558d775804708effe614d27c439c7461b96a9c880bf485f4be9d80')
sha256sums_aarch64=('06e5cfa0fb33c0385a8825f7f264bc4264cb3a60b7386aa5ebe5fe3f24808720')

package() {
  install -Dm755 "san" "${pkgdir}/usr/bin/san"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
