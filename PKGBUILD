# Maintainer: Theodore Huang <teddyhuangnan@gmail.com>
# Contributor: Antoni Marzec <marzeqmarzeq at gmail dot com>
#
# Generated from a template by an automated updater;
# changes made here are overwritten by the next update.

_basename=koharu
pkgname=${_basename}-bin
pkgver=0.127.3
pkgrel=1
pkgdesc="Manga translation tools"
arch=("x86_64" "aarch64")
url="https://github.com/koharu-rs/koharu"
license=("GPL-3.0")
depends=("gtk3" "gdk-pixbuf2" "glib2" "fontconfig" "openssl" "gcc-libs")
optdepends=(
  "llama.cpp: local LLM"
  "stable-diffusion.cpp: local image impainting"
)
provides=("$_basename")
conflicts=("$_basename")
options=("!debug")
makedepends=("libarchive")

_release="${url}/releases/download/${pkgver}"
source_x86_64=("${_basename}-${pkgver}-x86_64.deb::${_release}/Koharu_0.127.3_amd64.deb")
source_aarch64=("${_basename}-${pkgver}-aarch64.deb::${_release}/Koharu_0.127.3_arm64.deb")

sha256sums_x86_64=('cc7f3ef3e5df56be2aa15e6b6059564f65da9d3c585877c97978c8b287e83f34')
sha256sums_aarch64=('8e14faceca293ff2d3692ece6aec122ce5f0a2fb4a32a4691339e656c38335b1')

package() {
  bsdtar -xf "$srcdir/${_basename}-${pkgver}-${CARCH}.deb" 'data.tar.*'
  bsdtar -xf data.tar.* -C "$pkgdir"
}
