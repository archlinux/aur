# Maintainer: Iris Nkrichronos <irisnk@elrant.team>
# Contributor: Tobias Powalowski <tpowa@archlinux.org>
# Contributor: GreyXor <greyxor@protonmail.com>
# Contributor: Kyle Keen <keenerd@gmail.com>
# Contributor: Chris Tam <lchris314 at gmail dot com>
# Contributor: Daniel Micay <danielmicay at gmail dot com>
# Contributor: David Herrmann <dh.herrmann@googlemail dot com>

_pkgname=kmscon
pkgname=kmscon-hdr
pkgver=10.1.3
pkgrel=1
arch=('x86_64')
pkgdesc='KMS/DRM virtual console emulator (HDR modeset reset & highp shader patches)'
url='https://github.com/kmscon/kmscon'
license=('MIT')
depends=(
  bash
  dbus
  glib2
  glibc
  kmscon-terminfo
  libdrm
  libtsm
  libxkbcommon
  systemd-libs
  zlib
)
makedepends=(
  docbook-xsl
  freetype2
  git
  libxslt
  linux-api-headers
  libglvnd
  meson
  pango
)
optdepends=(
  'fontconfig: for freetype font rendering'
  'inotify-tools: for kmscon-launch-gui waiting mechanism'
  'libglvnd: for accelerated video output'
  'libx11: for XKB compose support'
  'pango: for pango font rendering'
)
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
source=(
  "git+${url}.git#tag=v${pkgver}"
  reset-hdr-on-modeset.patch
  highp-texture-coords.patch
)
b2sums=('ce162c56a15e5a0beb2c08ee6df41af4f6410686f8a8148e61c0057c44f2cb3c9384b97a9a3d875957ddc4612d5131ecf92199aa2f90f6ae2e68d52c48158df5'
        '9060c561a896e28f09184043885d6f1b1e85f22a55783ec4f91f7e55005aa378cfd20af9f6af24990751ceecca89dc1c890557f5342ae76a2f3470f4cf073670'
        'f7456d415923f64b2429ad375ae9fb4a087297f470058c6e98d1b1fa17d367c66e1174531b3acdf899d456c123f6fea4d63d0cbafa393ea28ef65b94d1b08c30')

prepare() {
  # https://github.com/kmscon/kmscon/issues/455
  patch -d "$_pkgname" -Np1 -i "$srcdir/reset-hdr-on-modeset.patch"
  # Fixed upstream after 10.1.3 in 283c54611f
  patch -d "$_pkgname" -Np1 -i "$srcdir/highp-texture-coords.patch"
}

build() {
  arch-meson "$_pkgname" build -Dtests=false
  meson compile -C build
}

package() {
  meson install -C build --destdir="$pkgdir"
  install -Dm644 "$_pkgname/COPYING" "$pkgdir/usr/share/licenses/$pkgname/COPYING"
  rm -r "$pkgdir"/usr/share/terminfo
}
