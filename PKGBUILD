# Maintainer: Nota maintainers <https://github.com/lqy306>
pkgname=nota-md-bin
pkgver=0.23.0unstable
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

_upstream_version='0.23.0-unstable'
_tag='v0.23.0-unstable'

source_x86_64=(
  "Nota_${_upstream_version}_amd64.deb::${url}/releases/download/${_tag}/Nota_${_upstream_version}_amd64.deb"
  "LICENSE-${pkgver}::${url}/raw/${_tag}/LICENSE"
)
source_aarch64=(
  "Nota_${_upstream_version}_arm64.deb::${url}/releases/download/${_tag}/Nota_${_upstream_version}_arm64.deb"
  "LICENSE-${pkgver}::${url}/raw/${_tag}/LICENSE"
)
sha256sums_x86_64=(
  'b9df06d60d0995a50037e2c47136b705177d28ecfac99b07cb7b2ce84f2c1bc8'
  '8a01e6bf5a0bd106681bb238420eb73b410d3470525636619f0b3b7f1a86e04f'
)
sha256sums_aarch64=(
  '8210f873dcced5861ba0332e21ccdb4fd69805260d6dda908c7f2909d6faf3f3'
  '8a01e6bf5a0bd106681bb238420eb73b410d3470525636619f0b3b7f1a86e04f'
)

package() {
  local data_tar deb
  case "$CARCH" in
    x86_64) deb="Nota_${_upstream_version}_amd64.deb" ;;
    aarch64) deb="Nota_${_upstream_version}_arm64.deb" ;;
  esac

  data_tar=$(bsdtar -tf "${srcdir}/${deb}" | awk '/^data\.tar\./ { print; found = 1; exit } END { exit !found }') || {
    echo "The Debian bundle has no data.tar.* payload" >&2
    return 1
  }
  bsdtar -xf "${srcdir}/${deb}" -C "$srcdir" "$data_tar"
  bsdtar -xf "${srcdir}/${data_tar}" -C "$pkgdir"
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
