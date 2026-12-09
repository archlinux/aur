# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rsigma-bin
pkgver=0.30.0
pkgrel=1
pkgdesc="Sigma detection rule toolkit: parser, linter, formatter and evaluator"
arch=('x86_64' 'aarch64')
url="https://github.com/timescale/rsigma"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/timescale/rsigma/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/rsigma-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/rsigma-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('1126322e2cc8d165adc4c792eeb195717de2bcc7b39be1ce77959d78e87ef685')
sha256sums_x86_64=('0e6f53379a544dcbc9320ba3c264cb62111bb2c9f9d247525f04509ef1e74942')
sha256sums_aarch64=('ec9089fe07d71efe9eaf7f746c9174651d1e4c6fd89e3af5dd2deac9db78ec83')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="." ;;
    aarch64) _dir="." ;;
  esac
  install -Dm755 "${_dir}/rsigma" "${pkgdir}/usr/bin/rsigma"
  install -Dm755 "${_dir}/rsigma-lsp" "${pkgdir}/usr/bin/rsigma-lsp"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
