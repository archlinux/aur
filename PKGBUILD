# Maintainer: William Horvath <william at horvath dot blog>

# Contributor: Alexandre Demers <alexandre.f.demers at gmail dot com>
# Contributor: Johannes Dewender  arch at JonnyJD dot net
# Contributor: Ionut Biru <ibiru at archlinux dot org>
# Contributor: Tom Newsom <Jeepster at gmx dot co dot uk>
# Contributor: Paul Mattal <paul at archlinux dot org>

pkgname="lib32-ffmpeg-minimal-dev"
pkgver=9.0.2
pkgrel=1
pkgdesc="A minimal set of lib32 headers and development libraries for ffmpeg"
arch=('x86_64')
url="https://ffmpeg.org"
license=('GPL-3.0-only')
makedepends=(
  'git'
  'lib32-gcc-libs'
)
options=(
  '!lto'
  '!debug'
  '!staticlibs'
  'strip'
)
source=(
  "git+https://github.com/FFmpeg/FFmpeg.git#tag=n${pkgver}"
)
b2sums=('97bd244a79088e862f349ef91ae75f7a02c1a0c8c1e21601abf6fa5acae1d721d104c2afa4e6e955d7caf18ffd511c175b1a3965b99cc1122754f191b9098bc5')

build() {
  export CFLAGS="${CFLAGS} -Wno-error=incompatible-pointer-types -Wno-error=int-conversion -m32"
  export CXXFLAGS="${CXXFLAGS} -Wno-error=incompatible-pointer-types -Wno-error=int-conversion -m32"
  export LDFLAGS="${LDFLAGS} -m32"
  export PKG_CONFIG_PATH="/usr/lib32/pkgconfig"

  cd FFmpeg

  ./configure \
    --prefix="/usr" \
    --libdir="/usr/lib32/ffmpeg-minimal-dev" \
    --shlibdir="/usr/lib32/ffmpeg-minimal-dev" \
    --incdir="/usr/include/${pkgname}" \
    --enable-shared \
    --disable-static \
    --disable-doc \
    --disable-programs \
    --disable-encoders \
    --disable-muxers \
    --disable-filters \
    --enable-gpl \
    --enable-version3 \
    --disable-debug \
    --disable-nonfree \
    --disable-hwaccels \
    --disable-vulkan \
    --arch=x86_32 \
    --target-os=linux \
    --cross-prefix= \
    --disable-asm

  # unconfigured makepkg.conf doesn't necessarily mean the user wants the compilation to take hours...
  if [ -z "${MAKEFLAGS}" ]; then
    make -j$(($(nproc) + 1))
  else
    make
  fi
}

package() {
  make DESTDIR="${pkgdir}" -C FFmpeg install

  rm -r "${pkgdir}/usr/share"
}
