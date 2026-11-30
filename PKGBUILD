# Maintainer: Nota maintainers <https://github.com/lqy306>
pkgname=nota-md-bin
pkgver=0.19.4beta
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

_upstream_version='0.19.4-beta'
_tag='v0.19.4-beta'

source_x86_64=(
  "Nota_${_upstream_version}_amd64.deb::${url}/releases/download/${_tag}/Nota_${_upstream_version}_amd64.deb"
  "LICENSE-${pkgver}::${url}/raw/${_tag}/LICENSE"
)
source_aarch64=(
  "Nota_${_upstream_version}_arm64.deb::${url}/releases/download/${_tag}/Nota_${_upstream_version}_arm64.deb"
  "LICENSE-${pkgver}::${url}/raw/${_tag}/LICENSE"
)
sha256sums_x86_64=(
  'fe53d43cf771a4b0d6d5467c299ea1d9b33f088162e4a3c2f642ee4ae435e42c'
  '8a01e6bf5a0bd106681bb238420eb73b410d3470525636619f0b3b7f1a86e04f'
)
sha256sums_aarch64=(
  '39d455cc1eebea5874896b911545991de4f10db72b1f7b15f38548a86f7d5198'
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
