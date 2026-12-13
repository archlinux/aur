# Maintainer: Theodore Huang <teddyhuangnan@gmail.com>
# Contributor: Antoni Marzec <marzeqmarzeq at gmail dot com>
#
# Generated from a template by an automated updater;
# changes made here are overwritten by the next update.

_basename=koharu
pkgname=${_basename}-bin
pkgver=0.121.5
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
source_x86_64=("${_basename}-${pkgver}-x86_64.deb::${_release}/Koharu_0.121.5_amd64.deb")
source_aarch64=("${_basename}-${pkgver}-aarch64.deb::${_release}/Koharu_0.121.5_arm64.deb")

sha256sums_x86_64=('b710acd03bb4d45335ea1975cad4d6834fb5b8c48d54ba93125c723316cde858')
sha256sums_aarch64=('060bc3948557e15dc9d6288f31483d61a59ecfc2d69e642134c42da3a9035803')

package() {
  bsdtar -xf "$srcdir/${_basename}-${pkgver}-${CARCH}.deb" 'data.tar.*'
  bsdtar -xf data.tar.* -C "$pkgdir"
}
