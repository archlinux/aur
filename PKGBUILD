# Maintainer: Nota maintainers <https://github.com/lqy306>
pkgname=nota-md-bin
pkgver=0.20.0unstable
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

_upstream_version='0.20.0-unstable'
_tag='v0.20.0-unstable'

source_x86_64=(
  "Nota_${_upstream_version}_amd64.deb::${url}/releases/download/${_tag}/Nota_${_upstream_version}_amd64.deb"
  "LICENSE-${pkgver}::${url}/raw/${_tag}/LICENSE"
)
source_aarch64=(
  "Nota_${_upstream_version}_arm64.deb::${url}/releases/download/${_tag}/Nota_${_upstream_version}_arm64.deb"
  "LICENSE-${pkgver}::${url}/raw/${_tag}/LICENSE"
)
sha256sums_x86_64=(
  'e9dd538ec1ebc608f42da9c6942e2461a5eff071a6e333971b1417f4df62f843'
  '8a01e6bf5a0bd106681bb238420eb73b410d3470525636619f0b3b7f1a86e04f'
)
sha256sums_aarch64=(
  '6437d0266f17e851a8df6a43c987403f18639f79a036a5f9bce99f9a0519c8cb'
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
