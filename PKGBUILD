# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=orca-agent-bin
pkgver=0.6.2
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
source_x86_64=("${pkgname}-${pkgver}-x86_64.tgz::${_dl}/blade-ai-risso-${pkgver}-linux-x64.tgz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tgz::${_dl}/blade-ai-risso-${pkgver}-linux-arm64.tgz")
sha256sums=('ca3956b24fe4d01f280e49f616774a467372007a090ebe9f56b1df7dbfb1de86')
sha256sums_x86_64=('bcb95b87016a7558a5090b881f2de12623a78932a968d552be95d006d109ff47')
sha256sums_aarch64=('9ff6975be4e42b8409fda47f6c74e70f6fb92a7368cbb2904ad6c85dc4a46885')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="package/vendor/x86_64-unknown-linux-gnu/bin" ;;
    aarch64) _dir="package/vendor/aarch64-unknown-linux-gnu/bin" ;;
  esac
  install -Dm755 "${_dir}/risso" "${pkgdir}/usr/bin/orca-agent"
  ln -s orca-agent "${pkgdir}/usr/bin/risso"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
