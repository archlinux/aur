# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=llm-cost-dashboard-bin
pkgver=1.5.1
pkgrel=1
pkgdesc="Prices every LLM API call from OpenAI, Anthropic and Claude Code logs, with a budget"
arch=('x86_64' 'aarch64')
url="https://github.com/Mattbusel/llm-cost-dashboard"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/llm-cost-dashboard-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/llm-cost-dashboard-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('a8150b2451351ca2311abf0bb627d018f904768b89a60c1300685b417460a647')
sha256sums_aarch64=('b26886b769d27768732fa93a729a0647e76b89771e1474068402e1ca35a8e2e8')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="llm-cost-dashboard-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="llm-cost-dashboard-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  cd "$_dir"
  install -Dm755 "llm-dash" "${pkgdir}/usr/bin/llm-dash"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
