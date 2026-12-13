# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=moai-adk-bin
pkgver=4.2650.1
pkgrel=1
pkgdesc="Spec-driven agentic development harness for Claude Code"
arch=('x86_64')
url="https://github.com/modu-ai/moai-adk"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_tag="moai-adk-v${pkgver}"
_dl="${url}/releases/download/${_tag}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/modu-ai/moai-adk/${_tag}/LICENSE"
        "${pkgname}-${pkgver}-README.md::https://raw.githubusercontent.com/modu-ai/moai-adk/${_tag}/README.md")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/moai-x86_64-unknown-linux-gnu.tar.xz")
sha256sums=('955dae34deb3b002225a6e3fee61c7b7570b289a8a6957f78cf8cf4da2102707'
            'a1f03a35248cc9a61a1a84f3bf880f8b64381c90acbe6dd493f0b6f2255fa1b8')
sha256sums_x86_64=('3d226dee53048386e40476ddbd471b05c7bd316b6e07c22b81dddb476855e9a7')

package() {
  local _lib="${pkgdir}/usr/lib/${pkgname%-bin}"
  install -Dm755 "moai-x86_64-unknown-linux-gnu/moai" -t "${_lib}/bin"
  cp -r --no-preserve=ownership moai-x86_64-unknown-linux-gnu/{skills,agents} "${_lib}/"
  install -dm755 "${pkgdir}/usr/bin"
  ln -s "/usr/lib/${pkgname%-bin}/bin/moai" "${pkgdir}/usr/bin/moai"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${pkgname}-${pkgver}-README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
