# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=orca-agent-bin
pkgver=0.5.30
pkgrel=1
pkgdesc="Terminal coding agent for DeepSeek"
arch=('x86_64' 'aarch64')
url="https://github.com/echovic/orca-agent"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/echovic/orca-agent/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tgz::${_dl}/blade-ai-orca-${pkgver}-linux-x64.tgz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tgz::${_dl}/blade-ai-orca-${pkgver}-linux-arm64.tgz")
sha256sums=('ca3956b24fe4d01f280e49f616774a467372007a090ebe9f56b1df7dbfb1de86')
sha256sums_x86_64=('22816740a2e68cbd07e9323753d82164848e6c79f032c7df9de2ec3df7b8f112')
sha256sums_aarch64=('5a32d74d8d136525d74590d2ccf2922b630282aea87e74935b158d50709c6e90')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="package/vendor/x86_64-unknown-linux-gnu/bin" ;;
    aarch64) _dir="package/vendor/aarch64-unknown-linux-gnu/bin" ;;
  esac
  install -Dm755 "${_dir}/orca" "${pkgdir}/usr/bin/orca-agent"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
