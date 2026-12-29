# Maintainer: blucher <rus.bondarenko2007@gmail.com>
pkgname=nymphalis-bin
_pkgname=nymphalis
pkgver=0.1.0
pkgrel=1
pkgdesc='Command-line download manager for gelbooru, desu.uno, mangadex, patreon, and kodik'
arch=('x86_64')
url='https://github.com/BlucherSKK/nymphalis'
license=('MIT')
depends=('glibc' 'gcc-libs')
optdepends=(
  'sqlite: read browser session cookies for desu.uno and patreon.com'
  'ffmpeg: remux and tag audio tracks for kodik downloads'
  'xdg-utils: open browser automatically during login'
)
provides=('nymphalis')
conflicts=('nymphalis')
_tag='0.1.0'
source=("${_pkgname}-${pkgver}-linux-amd64::https://github.com/BlucherSKK/nymphalis/releases/download/${_tag}/nymphalis-linux-amd64")
sha256sums=('3f3b6762796671f4b502544fc8cd773b52f39c98b7ac119b70460fc92487455d')

package() {
  install -Dm755 "${srcdir}/${_pkgname}-${pkgver}-linux-amd64" "${pkgdir}/usr/bin/${_pkgname}"
  DESTDIR="${pkgdir}" "${pkgdir}/usr/bin/${_pkgname}" add-shell-completions
}
