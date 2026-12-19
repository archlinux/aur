# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=forge-tui-bin
pkgver=0.7.2
pkgrel=1
pkgdesc="Terminal workspace with a file manager, Git client, code search and embedded shell"
arch=('x86_64' 'aarch64')
url="https://github.com/creature-studio/forge"
license=('MIT')
depends=('glibc' 'libgcc')
optdepends=('git: view and manage Git repositories')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/creature-studio/forge/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/forge-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/forge-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('bc43fd555713424bee7df82de5698d081b41e485dcf2fede48478260812d9999')
sha256sums_x86_64=('ec00b6931d66bf0f983c1faa1697b7d5a3c0459bb7de596f0394022c21e3c402')
sha256sums_aarch64=('659e59f7020da90c9c99d2cd4e94752092b5ee1ae190b07bad3b04de091786c2')

package() {
  install -Dm755 "forge" "${pkgdir}/usr/bin/forge-tui"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
