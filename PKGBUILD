# Maintainer: Theodore Huang <teddyhuangnan@gmail.com>
# Contributor: Antoni Marzec <marzeqmarzeq at gmail dot com>
#
# Generated from a template by an automated updater;
# changes made here are overwritten by the next update.

_basename=koharu
pkgname=${_basename}-bin
pkgver=0.121.0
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
source_x86_64=("${_basename}-${pkgver}-x86_64.deb::${_release}/Koharu_0.121.0_amd64.deb")
source_aarch64=("${_basename}-${pkgver}-aarch64.deb::${_release}/Koharu_0.121.0_arm64.deb")

sha256sums_x86_64=('34f78d5eb92f0a70c8a13d7efe84549777c10be8d73fe43d9ec5ebb4a82844ac')
sha256sums_aarch64=('cc08a3b90d7b5a6eb21f43ca19b28e8f6b4cc5ef9743444edef4c62d66afadef')

package() {
  bsdtar -xf "$srcdir/${_basename}-${pkgver}-${CARCH}.deb" 'data.tar.*'
  bsdtar -xf data.tar.* -C "$pkgdir"
}
