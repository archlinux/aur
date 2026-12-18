# Maintainer: Danya Generalov <danya@danya02.ru>
# FreeRDP with GOST TLS and RD Gateway smart card authentication.
# Installs into /opt/gost-rdp next to the system freerdp; launcher /usr/bin/gost-rdp (Rust, in
# launcher/), which also reads keys straight off a Rutoken S.

pkgname=gost-rdp
pkgver=0.4.3
pkgrel=2
_freerdpver=3.34.1
_gateway_proxy_commit=72e230fdc0862a4101c0e796fcca5959fb341f5e
_gostcommit=af2b7e69e855572202420ffc36bae06ccd70796b  # gost-engine v3.0.5-2
_libprovcommit=d5d381f71c90fe0c91f861784b715b189554f1f2  # its libprov submodule
pkgdesc="FreeRDP $_freerdpver with GOST TLS and RD Gateway smart card auth"
arch=(x86_64)
url="https://github.com/danya02/gost-rdp"
license=(Apache-2.0)
# The .so entries make makepkg record the soname the package was built against, so pacman refuses
# an upgrade that would break it instead of leaving it unable to start.
depends=(
  alsa-lib
  bash
  ffmpeg
  libavcodec.so
  libavutil.so
  libswresample.so
  libswscale.so
  fuse3
  glibc
  icu
  libicuuc.so
  jansson
  krb5
  libcups
  libgcc
  libjpeg-turbo
  libpng
  libpulse
  libstdc++
  libusb
  libwebp
  libx11
  libxcursor
  libxdamage
  libxext
  libxfixes
  libxi
  libxinerama
  libxkbcommon
  libxkbfile
  libxrandr
  libxrender
  libxtst
  openssl    # only the command line tool: openssl rehash, and printing certificates on PFX import
  openssl-3  # gost-engine needs the ENGINE API, which OpenSSL 4 removed
  libcrypto.so
  libssl.so
  pcsclite
  sdl3
  sdl3_ttf
  systemd-libs
  wayland
  zlib
)
makedepends=(
  cargo
  cmake
  git
  ninja
  xorgproto
)
optdepends=(
  'libsecret: read the RDP password from KWallet/gnome-keyring (secret-tool)'
  'pinentry: PIN and password dialog when started without a terminal'
  'ifd-rutokens: Rutoken S driver, to use the key on the token'
)
options=(!lto)
source=(
  "$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz"
  "freerdp-$_freerdpver-gateway-proxy.patch::https://raw.githubusercontent.com/danya02/gost-rdp/$_gateway_proxy_commit/freerdp-$_freerdpver-gateway-proxy.patch"
  "freerdp::git+https://github.com/FreeRDP/FreeRDP.git#tag=$_freerdpver"
  "gost-engine::git+https://github.com/gost-engine/engine.git#commit=$_gostcommit"
  "libprov::git+https://github.com/provider-corner/libprov.git#commit=$_libprovcommit"
)
_launcher="$pkgname-$pkgver/launcher"
sha256sums=('4cacc373c7b9943fc3dda56702104e1b3a40cd01d11397fa82db0105578462d2'
            '3d117d17f1aae834d4f184b53ed3dccb10343d285d216ae5edfe91e2b5446ae3'
            'baacfe9ca56d4354e4c9421b7bfe9ec9210588676b9a52f2ca9ba45740bd530c'
            '1ebb4522a72190d611cfdae13255e4ac48efbc1a935e17efa6c5513e7f7cddf9'
            '8a76442a96a14c63dca8b3dbf7557ddda6a715559a88bfc1e8a8830cc5ffb791')

prepare() {
  git -C gost-engine submodule init
  git -C gost-engine config submodule.libprov.url "$srcdir/libprov"
  git -C gost-engine -c protocol.file.allow=always submodule update

  patch -d freerdp -Np1 -i "$srcdir/$pkgname-$pkgver/freerdp-$_freerdpver-gost-gateway.patch"
  patch -d freerdp -Np1 -i "$srcdir/freerdp-$_freerdpver-gateway-proxy.patch"
  patch -d freerdp -Np1 -i "$srcdir/$pkgname-$pkgver/freerdp-$_freerdpver-sdl-events.patch"
  patch -d freerdp -Np1 -i "$srcdir/$pkgname-$pkgver/freerdp-$_freerdpver-sdl-resizable.patch"
  patch -d freerdp -Np1 -i "$srcdir/$pkgname-$pkgver/freerdp-$_freerdpver-sdl-launcher-retry.patch"

  cargo fetch --locked --manifest-path "$_launcher/Cargo.toml" --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  # Build everything against openssl-3, not the OpenSSL 4 headers in /usr/include.
  export CFLAGS="-I/usr/include/openssl-3 $CFLAGS" CXXFLAGS="-I/usr/include/openssl-3 $CXXFLAGS"
  export PKG_CONFIG_PATH=/usr/lib/openssl-3/pkgconfig
  local openssl3=(
    -D OPENSSL_ROOT_DIR=/usr
    -D OPENSSL_INCLUDE_DIR=/usr/include/openssl-3
    -D OPENSSL_CRYPTO_LIBRARY=/usr/lib/openssl-3/libcrypto.so
    -D OPENSSL_SSL_LIBRARY=/usr/lib/openssl-3/libssl.so
  )

  # shellcheck disable=SC2086
  gcc $CPPFLAGS $CFLAGS -Wall "$pkgname-$pkgver/gost-pfx2pem.c" -o gost-pfx2pem $LDFLAGS \
    -L/usr/lib/openssl-3 -lcrypto

  # SKIP_RPATH: the modules are not installed by cmake, so they would keep the build RUNPATH
  # "/usr/lib/openssl-3:", whose empty entry means the current directory
  cmake -S gost-engine -B build-gost -G Ninja -W no-dev \
    -D CMAKE_BUILD_TYPE=Release \
    "${openssl3[@]}" \
    -D CMAKE_SKIP_RPATH=ON \
    -D OPENSSL_ENGINES_DIR=/opt/gost-rdp/lib/gost
  cmake --build build-gost --target gost_engine gost_prov

  local cmake_options=(
    -S freerdp
    -B build-freerdp
    -G Ninja
    -W no-dev
    "${openssl3[@]}"
    -D CMAKE_BUILD_TYPE=Release
    -D CMAKE_INSTALL_PREFIX=/opt/gost-rdp
    -D CMAKE_INSTALL_LIBDIR=lib
    -D BUILD_TESTING=OFF
    -D CHANNEL_URBDRC_CLIENT=ON
    -D WITH_SERVER=OFF
    -D WITH_SAMPLE=OFF
    -D WITH_PROXY=OFF
    -D WITH_SHADOW=OFF
    -D WITH_PLATFORM_SERVER=OFF
    -D WITH_MANPAGES=OFF
    -D WITH_WINPR_TOOLS=OFF
    -D WITH_CHANNELS=ON
    -D WITH_CLIENT_CHANNELS=ON
    -D WITH_X11=ON
    -D WITH_WAYLAND=OFF
    -D WITH_CLIENT_SDL3=ON
    -D WITH_CLIENT_SDL2=OFF
    -D WITH_ALSA=ON
    -D WITH_PULSE=ON
    # these two default to whatever the build machine has installed
    -D WITH_SNDIO=OFF
    -D WITH_OSS=OFF
    -D WITH_CUPS=ON
    -D WITH_FUSE=ON
    -D WITH_PCSC=ON
    -D WITH_FFMPEG=ON
    -D WITH_DSP_FFMPEG=ON
    -D WITH_SWSCALE=ON
    -D WITH_JPEG=ON
    -D WITH_ICU=ON
    -D WITH_KRB5=ON
    -D WITH_VERBOSE_WINPR_ASSERT=OFF
    -D WINPR_UTILS_IMAGE_JPEG=ON
    -D WINPR_UTILS_IMAGE_PNG=ON
    -D WINPR_UTILS_IMAGE_WEBP=ON
  )
  cmake "${cmake_options[@]}"
  cmake --build build-freerdp

  CARGO_TARGET_DIR="$srcdir/launcher-target" \
    cargo build --frozen --release --manifest-path "$_launcher/Cargo.toml"
}

check() {
  CARGO_TARGET_DIR="$srcdir/launcher-target" \
    cargo test --frozen --release --manifest-path "$_launcher/Cargo.toml"
}

package() {
  DESTDIR="$pkgdir" cmake --install build-freerdp
  # headers, pkg-config and cmake files are of no use outside this package
  rm -rf "$pkgdir"/opt/gost-rdp/{include,lib/pkgconfig,lib/cmake}

  install -Dm755 build-gost/bin/gost.so build-gost/bin/gostprov.so -t "$pkgdir/opt/gost-rdp/lib/gost/"
  install -Dm755 gost-pfx2pem -t "$pkgdir/opt/gost-rdp/bin/"
  install -Dm755 launcher-target/release/gost-rdp -t "$pkgdir/usr/bin/"
  cd "$pkgname-$pkgver"
  install -Dm644 openssl-gost.cnf openssl-gostprov.cnf -t "$pkgdir/opt/gost-rdp/etc/"
  install -Dm755 gost-rdp-import-pfx -t "$pkgdir/usr/bin/"
}
