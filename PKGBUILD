# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=puls-bin
pkgver=0.10.0
pkgrel=1
pkgdesc="System monitoring and management tool"
arch=('x86_64' 'aarch64')
url="https://github.com/word-sys/puls"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/puls-${pkgver}-x86_64-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/puls-${pkgver}-aarch64-linux-musl.tar.gz")
sha256sums_x86_64=('d0cbf42376fc9c78b48fc908c9e8828b3ba6751de1f03eefc4afb4d385eded2b')
sha256sums_aarch64=('961de6da774d300016c50b17864d306cc3bd0e3ed8ebb20aafa53709d4d54773')

package() {
  install -Dm755 "puls" "${pkgdir}/usr/bin/puls"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
