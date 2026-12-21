# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=trueblocks-core-bin
pkgver=6.9.0
pkgrel=1
pkgdesc="Local-first indexing and querying of Ethereum data"
arch=('x86_64' 'aarch64')
url="https://github.com/TrueBlocks/trueblocks-core"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/trueblocks-core_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/trueblocks-core_linux_arm64.tar.gz")
sha256sums_x86_64=('d7d8f04966a41d8e651d1e440d852d4041bf20056f16ba4ee1d7bbcadb2ce034')
sha256sums_aarch64=('82308e32f869ef31b49a0112add484b4e09e3208b84ac25334a2a9910aa6a055')

package() {
  install -Dm755 chifra -t "${pkgdir}/usr/bin"
  # Since 6.9.0 the program is named chifra; keep the old command name working
  ln -s chifra "${pkgdir}/usr/bin/trueblocks-core"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
