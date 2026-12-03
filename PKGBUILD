# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=bruin-bin
pkgver=0.11.843
pkgrel=1
pkgdesc="Build data pipelines with SQL and Python, ingest data from different sources, add quality checks, and build end-to-end flows"
arch=('x86_64' 'aarch64')
url="https://github.com/bruin-data/bruin"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/bruin_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/bruin_Linux_arm64.tar.gz")
sha256sums_x86_64=('c1e11b31644f7a6b9589a16d19c1251ef3498bbd6fc36fe55af009a16fe0617d')
sha256sums_aarch64=('8bc0c49e726cb8f76368b9836e94760f3111d4e57d6ffc7623d72dfb754cfa38')

package() {
  install -Dm755 "bruin" "${pkgdir}/usr/bin/bruin"
  install -Dm644 "LICENSE.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
