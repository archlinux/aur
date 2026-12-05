# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openbitfun-cli-bin
pkgver=1.0.13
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
sha256sums_x86_64=('745a9725acd611b643e92a9a490a522d7af6f05f0e325c323c07c13c13a79836')
sha256sums_aarch64=('9c019770f6f381ef327988449a10268b9ba34ef661a18c8398c95bb488579d07')

package() {
  install -d "${pkgdir}/opt/${pkgname}" "${pkgdir}/usr/bin"
  cp -r "${_dir}/." "${pkgdir}/opt/${pkgname}/"
  chmod 755 "${pkgdir}/opt/${pkgname}/openbitfun"
  ln -s "/opt/${pkgname}/openbitfun" "${pkgdir}/usr/bin/openbitfun"
  install -d "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s "/opt/${pkgname}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  ln -s "/opt/${pkgname}/THIRD_PARTY_NOTICES.md" "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES.md"
}
