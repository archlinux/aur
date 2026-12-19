# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=texo-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="LaTeX resume editor with live PDF preview and optional AI assistance"
arch=('x86_64' 'aarch64')
url="https://github.com/hexaquarks/texo"
license=('MIT')
depends=('bubblewrap' 'dbus' 'glibc' 'libgcc' 'poppler' 'tectonic')
optdepends=('openai-codex: use a ChatGPT account for AI assistance')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/texo-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/texo-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('de3458f771d25af50e492390e305fe124a69456f015d03e01227eab0d3b55a67')
sha256sums_aarch64=('b97eb6bef2a2e952bcd710e2b0596fbcbd70fd2704eb806d341d49629634f013')

package() {
  cd "texo-${CARCH}-unknown-linux-gnu"
  install -Dm755 "texo" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
