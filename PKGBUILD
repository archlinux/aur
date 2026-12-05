# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rsigma-bin
pkgver=0.29.0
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
sha256sums_x86_64=('77aa5169f6f3f13ea46b6ee28e12ed8815ce6ed18958c3b1b054d472caa7cf4a')
sha256sums_aarch64=('f579574f354968cf9f12279dd1f66752956daf62fd2977f3bafc8ec76f09ae43')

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
