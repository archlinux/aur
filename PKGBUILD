# Maintainer: Nota maintainers <https://github.com/lqy306>
pkgname=nota-md-bin
pkgver=0.20.10
pkgrel=1
pkgdesc='Local-first WYSIWYG Markdown editor with Lua extensions'
arch=('x86_64' 'aarch64')
url='https://github.com/Nota-MD/Nota'
license=('BSD')
depends=(
  'gtk3'
  'gtk4'
  'libsoup3'
  'webkit2gtk-4.1'
)
provides=('nota-md')
conflicts=('nota' 'nota-md' 'nota-md-git')
options=('!debug' '!strip')

_upstream_version='0.20.10'
_tag='v0.20.10'

source_x86_64=(
  "Nota_${_upstream_version}_amd64.deb::${url}/releases/download/${_tag}/Nota_${_upstream_version}_amd64.deb"
  "LICENSE-${pkgver}::${url}/raw/${_tag}/LICENSE"
)
source_aarch64=(
  "Nota_${_upstream_version}_arm64.deb::${url}/releases/download/${_tag}/Nota_${_upstream_version}_arm64.deb"
  "LICENSE-${pkgver}::${url}/raw/${_tag}/LICENSE"
)
sha256sums_x86_64=(
  'ae000467e21dad2cd18cc115d93f39b35e50a3f39459fd0f6f6f6892df51c9b2'
  '8a01e6bf5a0bd106681bb238420eb73b410d3470525636619f0b3b7f1a86e04f'
)
sha256sums_aarch64=(
  'e8459974f30af5460f89ee3fdb18ed0a9bcc45a55749aea474270c98bd0bb3c2'
  '8a01e6bf5a0bd106681bb238420eb73b410d3470525636619f0b3b7f1a86e04f'
)

package() {
  local deb
  case "$CARCH" in
    x86_64) deb="Nota_${_upstream_version}_amd64.deb" ;;
    aarch64) deb="Nota_${_upstream_version}_arm64.deb" ;;
  esac

  bsdtar -xf "${srcdir}/${deb}" -C "$srcdir" data.tar.gz
  bsdtar -xf "${srcdir}/data.tar.gz" -C "$pkgdir"
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
