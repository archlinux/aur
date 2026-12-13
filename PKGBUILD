# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agenttrace-bin
pkgver=0.11.0
pkgrel=1
pkgdesc="Audit AI coding agent sessions: cost, tokens, latency and failures"
arch=('x86_64' 'aarch64')
url="https://github.com/luoyuctl/agenttrace"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/luoyuctl/agenttrace/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/agenttrace-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/agenttrace-linux-arm64")
sha256sums=('8df27a8843a00ee6fb604cd381ffef57f5fda4698072d824f98112a9cf0e0439')
sha256sums_x86_64=('be0d47bccc3dc1509697703c33c5d6df1732c00f16b6bd9ae874360e9e4c587a')
sha256sums_aarch64=('c5c2aa3646828240c89de922c5737172dbad0108f90d7f5f78e67947adbd8443')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/agenttrace"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
