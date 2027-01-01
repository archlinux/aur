# Maintainer: Colin Keenan <colinnkeenan at gmail dot com>
#
# Arch's 'freerdp' package plus fixes for RemoteApp (RAIL) windows, needed for
# Store apps such as Microsoft Treasure Hunt under WinApps: two in the X11
# client (xfreerdp3) and one in the SDL client (sdl-freerdp3), the native
# Wayland client. Everything else is identical to the official package:
#   https://gitlab.archlinux.org/archlinux/packaging/packages/freerdp
# Packaging credit: Sergej Pupykin, David Runge, Stijn Segers.
#
# The fixes have been offered upstream (FreeRDP pull requests #14784 for the
# X11 client and #14810 for the SDL client). Once a FreeRDP release contains
# them this package is no longer needed; to go back to the official package:
#   sudo pacman -S freerdp

pkgname=freerdp-winapps
pkgver=3.35.1
_libver=${pkgver/.*/}
pkgrel=1
epoch=2
pkgdesc="Free implementation of the Remote Desktop Protocol (RDP), with RemoteApp window fixes for WinApps"
arch=(x86_64)
url="https://www.freerdp.com/"
license=(Apache-2.0)
depends=(
  fuse3
  glibc
  jansson
  libcups
  libgcc
  libstdc++
  libx11
  libxcursor
  libxext
  libxdamage
  libxfixes
  libxkbcommon
  libxi
  libxinerama
  libxkbfile
  libxrandr
  libxrender
  libxtst
  sdl3
  sdl3_ttf
  sndio
  systemd-libs
  wayland
)
makedepends=(
  alsa-lib
  cmake
  ffmpeg
  git
  icu
  krb5
  libcbor
  libfido2
  libjpeg-turbo
  libp11
  libpng
  libpulse
  libusb
  libwebp
  ninja
  openssl
  pam
  pkcs11-helper
  xorgproto
  zlib
)
provides=(
  "freerdp=$epoch:$pkgver"
  libfreerdp-client$_libver.so
  libfreerdp-server-proxy$_libver.so
  libfreerdp-server$_libver
  libfreerdp-shadow-subsystem$_libver.so
  libfreerdp-shadow$_libver.so
  libfreerdp$_libver.so
  libwinpr-tools$_libver.so
  libwinpr$_libver.so
)
conflicts=(freerdp)
source=(
  "freerdp::git+https://github.com/FreeRDP/FreeRDP.git#tag=$pkgver"
  0001-x11-rail-accept-growing-window-size-updates.patch
  0002-x11-rail-manage-windows-that-stop-being-popups.patch
  0003-sdl-rail-make-full-screen-popups-that-shrink-application-windows.patch
)
sha512sums=('f957d550e2cd4ba5de08bf2a96300fccaeea32c8e2ab502ec6d61c10598ecd4b1ec27f026353fcf781f47ebb5e7d1636af321b54b08994791c870b4968c45717'
            'f06e8c9c58f96e633757860b31c72419c4797442f671f3abab81c12ae002edab5619b863bca4c8d24d2a6b405e5d66c8bb03d43df8e2fd0b9acca4cd513ccfc7'
            '2f95f4f074ab0125e44061eb9ca6c47e9250c4606514dc35dd7e2f5c53de0bfab535be19d7d334c43011450f58aa869b95c64c44f95d922d62431b7ac0620476'
            'b025d1d6dadcc823c646b1514ecee2b6ff8f457df06a4e296611116e0fa0ecec954edb49168058c36c45553b7d415b3b5627eb6106373039a77a4bff8aa33f53')

prepare() {
  cd freerdp
  local p
  for p in "${source[@]}"; do
    [[ $p == *.patch ]] || continue
    echo "Applying $p"
    patch -Np1 -i "$srcdir/$p"
  done
}

build() {
  # gcc14 buildfix
  export CFLAGS+=" -Wno-incompatible-pointer-types"
  export CXXFLAGS+=" -Wno-incompatible-pointer-types"

  local cmake_options=(
    -B build
    -D CHANNEL_RDPECAM_CLIENT=ON
    -D CHANNEL_RDPEWA=ON
    -D CHANNEL_RDPEWA_CLIENT=ON
    -D CHANNEL_URBDRC_CLIENT=ON
    -D CMAKE_BUILD_TYPE=Release
    -D CMAKE_INSTALL_LIBDIR=lib
    -D CMAKE_INSTALL_PREFIX=/usr
    -D CMAKE_SKIP_INSTALL_RPATH=ON
    -D PROXY_PLUGINDIR=/usr/lib/freerdp/server/proxy/plugins
    -D RDTK_FORCE_STATIC_BUILD=ON  # prevent file conflicts with freerdp2
    -D UWAC_FORCE_STATIC_BUILD=ON  # prevent file conflicts with freerdp2
    -D WINPR_UTILS_IMAGE_JPEG=ON
    -D WINPR_UTILS_IMAGE_PNG=ON
    -D WINPR_UTILS_IMAGE_WEBP=ON
    -D WITH_ALSA=ON
    -D WITH_BINARY_VERSIONING=ON  # prevent file conflicts with freerdp2
    -D WITH_CHANNELS=ON
    -D WITH_CLIENT_CHANNELS=ON
    -D WITH_CLIENT_SDL3=ON
    -D WITH_CLIENT_SDL2=OFF
    -D WITH_CUPS=ON
    -D WITH_DSP_FFMPEG=ON
    -D WITH_FFMPEG=ON
    -D WITH_FUSE=ON
    -D WITH_ICU=ON
    -D WITH_JPEG=ON
    -D WITH_PCSC=ON
    -D WITH_PULSE=ON
    -D WITH_SERVER=ON
    -D WITH_SERVER_CHANNELS=ON
    -D WITH_SWSCALE=ON
    -D WITH_SYSTEMD=ON
    # Same as the official package. Since FreeRDP 3.32 hardware decoding is
    # only used when the client is started with /gdi:hw.
    -D WITH_VAAPI=ON
    -D WITH_VERBOSE_WINPR_ASSERT=OFF
    -D WITH_WAYLAND=ON
    -D WITH_WINPR_TOOLS=ON
    -D WITH_X11=ON
    -G Ninja
    -S freerdp
    -W no-dev
  )

  cmake "${cmake_options[@]}"
  cmake --build build --verbose
}

check() {
  ctest --test-dir build --output-on-failure --stop-on-failure -j$(nproc)
}

package() {
  depends+=(
    alsa-lib libasound.so
    ffmpeg libavcodec.so libavutil.so libswresample.so libswscale.so
    icu libicuuc.so
    krb5 libk5crypto.so libkrb5.so
    libcbor libcbor.so
    libfido2 libfido2.so
    libjpeg-turbo libjpeg.so
    libpng libpng16.so
    libpulse libpulse.so
    libusb libusb-1.0.so
    libwebp libwebp.so
    openssl libcrypto.so libssl.so
    pam libpam.so
    zlib libz.so
  )

  DESTDIR="$pkgdir" cmake --install build
  install -vDm 644 freerdp/{ChangeLog,README.md} -t "$pkgdir/usr/share/doc/$pkgname/"
}
