# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tailpipe-bin
pkgver=0.12.0
pkgrel=1
pkgdesc="Open-source SIEM for log analysis from the terminal, powered by DuckDB"
arch=('x86_64' 'aarch64')
url="https://github.com/turbot/tailpipe"
license=('AGPL-3.0-only')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/turbot/tailpipe/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tailpipe.linux.amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tailpipe.linux.arm64.tar.gz")
sha256sums=('8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef')
sha256sums_x86_64=('ec580d9c28234057c773cbfc726586935e6e2286bb9f5e07045edd3a8b0f2237')
sha256sums_aarch64=('88364f87ade310dccb5de0a30661283bdfd215634d85129258b9a4c20fbc8445')

package() {
  install -Dm755 "tailpipe" "${pkgdir}/usr/bin/tailpipe"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
