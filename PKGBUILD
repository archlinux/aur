# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=miao-bin
_pkgname=miao
pkgver=0.5.35
pkgrel=1
pkgdesc="Terminal AI coding agent that works with your own model providers"
arch=('x86_64' 'aarch64')
url="https://github.com/mttydev/miao"
license=('MIT')
depends=('glibc')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/miao-linux-x64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/miao-linux-arm64.tar.gz")
sha256sums_x86_64=('932787b0f1a01e50972e447dce78c134c3bf9f0e636cd937d4b29f8ce62f6f81')
sha256sums_aarch64=('08002ccdb2e93fc75f12522c9cda9fb4b2c132a4edaef617cf4198f0bb1f4e93')

package() {
  install -Dm755 miao miao-remote -t "${pkgdir}/usr/bin"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
