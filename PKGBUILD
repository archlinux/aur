# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tailpipe-bin
pkgver=0.10.1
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
sha256sums_x86_64=('430d67498a30bf4c5c4ab2f63d338e7da5e4f4c67a5da30ef0e7181a07b7bca2')
sha256sums_aarch64=('46219b6d2600982c46b1cdb3a6da3052033125a6d09bb851f1ea44906dd6ccb5')

package() {
  install -Dm755 "tailpipe" "${pkgdir}/usr/bin/tailpipe"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
