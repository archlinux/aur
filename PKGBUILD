# Maintainer: Denys Sedchenko <aur@x1unix.dev>
pkgname=codex-acp
_npmname=codex-acp
_npmscope=agentclientprotocol
pkgver=2.16.1
pkgrel=1
pkgdesc="ACP adapter for OpenAI Codex"
arch=('x86_64' 'aarch64')
url="https://github.com/agentclientprotocol/codex-acp"
license=('Apache-2.0')
depends=(
  'nodejs'
)
makedepends=('npm')
options=('!debug')
source=("https://registry.npmjs.org/@${_npmscope}/${_npmname}/-/${_npmname}-${pkgver}.tgz")
noextract=("${_npmname}-${pkgver}.tgz")
sha256sums=('47decb2b1871bac53a3605c386e38a056850c010656f56a19e7668ee87f0eb81')

package() {
  npm install \
    --cache "${srcdir}/npm-cache" \
    --global \
    --prefix "${pkgdir}/usr" \
    "${srcdir}/${_npmname}-${pkgver}.tgz"

  # npm can create directories with non-deterministic permissions.
  find "${pkgdir}/usr" -type d -exec chmod 755 '{}' +

  install -d "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s \
    "/usr/lib/node_modules/@${_npmscope}/${_npmname}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
