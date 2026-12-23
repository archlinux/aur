# Maintainer: Theodore Huang <teddyhuangnan@gmail.com>
# Contributor: Antoni Marzec <marzeqmarzeq at gmail dot com>
#
# Generated from a template by an automated updater;
# changes made here are overwritten by the next update.

_basename=koharu
pkgname=${_basename}-bin
pkgver=0.128.0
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
source_x86_64=("${_basename}-${pkgver}-x86_64.deb::${_release}/Koharu_0.128.0_amd64.deb")
source_aarch64=("${_basename}-${pkgver}-aarch64.deb::${_release}/Koharu_0.128.0_arm64.deb")

sha256sums_x86_64=('f81c66262e19ff002db7568eb9baaa088dcfebab64b39753fbcbefa74eca6d19')
sha256sums_aarch64=('f3c0be94a7b23bac6caee8ac72a4862a092fe5bd78f266281b4c1c4593bcbab6')

package() {
  bsdtar -xf "$srcdir/${_basename}-${pkgver}-${CARCH}.deb" 'data.tar.*'
  bsdtar -xf data.tar.* -C "$pkgdir"
}
