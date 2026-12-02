# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openbitfun-cli-bin
pkgver=1.0.12
pkgrel=1
_dir="openbitfun-cli-${pkgver}-${CARCH}-unknown-linux-gnu"
pkgdesc="Terminal coding agent and assistant from the OpenBitFun project"
arch=('x86_64' 'aarch64')
url="https://github.com/gcwing/openbitfun"
license=('MIT')
depends=('glibc' 'libgcc' 'zlib')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug' '!strip')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/openbitfun-cli-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/openbitfun-cli-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('b3fd2b2ab20169cb74c5884af5ea0c3c66510158c057cf24586f6ef9131b0abe')
sha256sums_aarch64=('b7eb967df8da2a0a3cb8588e34752251c5f762544b2ba175b1376fccb111e520')

package() {
  install -d "${pkgdir}/opt/${pkgname}" "${pkgdir}/usr/bin"
  cp -r "${_dir}/." "${pkgdir}/opt/${pkgname}/"
  chmod 755 "${pkgdir}/opt/${pkgname}/openbitfun"
  ln -s "/opt/${pkgname}/openbitfun" "${pkgdir}/usr/bin/openbitfun"
  install -d "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s "/opt/${pkgname}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  ln -s "/opt/${pkgname}/THIRD_PARTY_NOTICES.md" "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES.md"
}
