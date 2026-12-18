# Maintainer: felinae <eugene1998sz at gmail dot com>
pkgname=multica-cli-bin
_pkgname=multica-cli
pkgver=1.1.0
pkgrel=1
pkgdesc="Agent skill for operating Multica through the local CLI (Claude Code, Codex, Cursor)"
arch=('any')
url="https://github.com/multica-ai/multica-cli"
license=('MIT')
depends=('multica')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=("${_pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('551e7bca2edfe5a9216b0b50437ca5810818c71278340b740d68b2041a4e4fb5')

package() {
  cd "${_pkgname}-${pkgver}"

  local _dest="${pkgdir}/usr/share/${_pkgname}"
  install -dm755 "${_dest}"
  cp -r --no-preserve=ownership .claude-plugin .cursor skills "${_dest}/"
  find "${_dest}" -type d -exec chmod 755 {} +
  find "${_dest}" -type f -exec chmod 644 {} +

  install -Dm644 README.md README.zh.md EXAMPLES.md CURSOR.md -t "${pkgdir}/usr/share/doc/${_pkgname}/"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
