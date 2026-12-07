# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cortexdb-bin
pkgver=2.179.3
pkgrel=1
pkgdesc="Local-first AI agent memory with a knowledge graph in one SQLite file"
arch=('x86_64' 'aarch64')
url="https://github.com/liliang-cn/cortexdb"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/liliang-cn/cortexdb/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cortexdb-grpc_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cortexdb-grpc_linux_arm64.tar.gz")
sha256sums=('d9d06b2de5041e1de210cfbcf4fffcc7ae8bf4e151a1925285105a6794e0cde5')
sha256sums_x86_64=('1a3c0efeea12d2134bd135daaaca1b125d17be6bf8a4a8828c8c2bb741aca8b6')
sha256sums_aarch64=('df8a87adfab8cc63a46e56b9ffb5d55b6de19209eaaf3f4996e13ef8da89a7ca')

package() {
  install -Dm755 "cortexdb-grpc" "${pkgdir}/usr/bin/cortexdb-grpc"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
