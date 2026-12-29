# Maintainer: VxidDev <kolesnikov.stas@proton.me>
pkgname=arc-lang
pkgver=0.7.0.beta
pkgrel=1
pkgdesc="A simple, interpreted programming language written in C."
arch=('x86_64')
url="https://github.com/VxidDev/Arc"
license=('GPL-3.0-only')
options=('!debug')
depends=('glibc' 'sdl3' 'sdl3_image' 'sdl3_mixer' 'curl' 'libffi' 'yyjson')
makedepends=('git')
source=("git+https://github.com/VxidDev/Arc.git#tag=v0.7.0-beta")
sha256sums=('5d1a19f5d9ffb04b046f0899880915d5697bcf30b7ce465deb3f7c02f0d8ff7e')

prepare() {
  cd "Arc"
  # Packages must run on any x86_64 CPU, not only the one that built them.
  sed -i -E '/^[[:space:]]*-m(arch|tune)=native \\$/d' makefile stdlib/clib/*/makefile
}

build() {
  cd "Arc"
  make PREFIX=/usr release

  # In this release "make install" cannot build the native modules itself.
  local mod
  for mod in json ui image mixer; do
    make -C "stdlib/clib/$mod" release
  done

  # The net module installs libaxionetd before linking to it, so give it a
  # staging directory. At run time the library is found next to libarcnet.so.
  LIBRARY_PATH="$srcdir/stage/usr/lib" LD_RUN_PATH='$ORIGIN' \
    make -C stdlib/clib/net DESTDIR="$srcdir/stage" PREFIX=/usr release
}

package() {
  cd "Arc"
  make DESTDIR="$pkgdir" PREFIX=/usr install

  # The installer in this release misses these two. The image makefile really
  # does write to "buildlibarcimage.so".
  local clib="$pkgdir/usr/share/arc/lib/clib"
  install -Dm755 stdlib/clib/net/build/libarcnet.so "$clib/libarcnet.so"
  install -Dm755 stdlib/clib/image/buildlibarcimage.so "$clib/libarcimage.so"
}
