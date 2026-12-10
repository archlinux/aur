# Maintainer: Theodore Huang <teddyhuangnan@gmail.com>
# Contributor: Antoni Marzec <marzeqmarzeq at gmail dot com>
#
# Generated from a template by an automated updater;
# changes made here are overwritten by the next update.

_basename=koharu
pkgname=${_basename}-bin
pkgver=0.117.4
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
source_x86_64=("${_basename}-${pkgver}-x86_64.deb::${_release}/Koharu_0.117.4_amd64.deb")
source_aarch64=("${_basename}-${pkgver}-aarch64.deb::${_release}/Koharu_0.117.4_arm64.deb")

sha256sums_x86_64=('9234b5de2fef538a7fc594d2231705515b5003dce0e4f494068c8e29a8b52e2f')
sha256sums_aarch64=('fb8ee4c29aa89944d277689ad48609a8d9a31abbba4755c2bc6f1b77e3856163')

package() {
  bsdtar -xf "$srcdir/${_basename}-${pkgver}-${CARCH}.deb" 'data.tar.*'
  bsdtar -xf data.tar.* -C "$pkgdir"
}
