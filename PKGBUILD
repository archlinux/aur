# Maintainer: Shaun
#
# This is the source build of ElegooSlicer. The build recipe is derived from
# the upstream `build_linux.sh` (v1.5.3.5), run as `./build_linux.sh -r -d -s`
# for Arch Linux:
#
#   * `-d` builds the bundled third-party dependencies from `deps/` into
#      deps/build/ElegooSlicer_dep/usr/local
#   * `-s` configures and builds the ElegooSlicer target with those deps
#   * `-r` skips upstream's RAM/disk sanity checks (makepkg/chroots vary)
#
# The upstream script is not called directly because its final step also
# builds an AppImage/portable tree, which is redundant for a system package.
# The CMake flags below are exactly the ones build_linux.sh passes, plus the
# FHS install layout (`SLIC3R_FHS=1`) used by distributions.
#
# NOTE: The dependency bundle is downloaded by CMake's ExternalProject at
# build time (Boost, wxWidgets, OpenVDB, OpenCASCADE, OpenCV, ...). Network
# access is therefore required while building, as is the case for the
# orca-slicer/source packages in the AUR.

pkgname=elegoo-slicer
pkgver=1.5.3.5
pkgrel=1
pkgdesc="Open-source slicer for FDM 3D printers (Elegoo)"
arch=('x86_64')
url="https://github.com/ELEGOO-3D/ElegooSlicer"
license=('AGPL-3.0-only')
depends=(
  'at-spi2-core'
  'cairo'
  'dbus'
  'expat'
  'fontconfig'
  'freetype2'
  'gdk-pixbuf2'
  'glib2'
  'glu'
  'gspell'
  'gst-libav'
  'gst-plugins-bad-libs'
  'gst-plugins-base'
  'gst-plugins-good'
  'gstreamer'
  'gtk3'
  'harfbuzz'
  'hicolor-icon-theme'
  'libglvnd'
  'libice'
  'libjpeg-turbo'
  'libmspack'
  'libnotify'
  'libsecret'
  'libsm'
  'libsoup3'
  'libva'
  'libx11'
  'libxext'
  'libxkbcommon'
  'mesa'
  'pango'
  'wayland'
  'webkit2gtk-4.1'
  'xz'
  'zlib'
)
makedepends=(
  'autoconf'
  'automake'
  'cmake'
  'gettext'
  'git'
  'libtool'
  'm4'
  'ninja'
  'perl'
  'pkgconf'
  'texinfo'
  'unzip'
  'wayland-protocols'
  'wget'
)
optdepends=(
  'mesa-utils: glxinfo, needed by the Wayland/NVIDIA workaround in the launcher'
  'nvidia-utils: nvidia-smi, needed by the Wayland/NVIDIA workaround in the launcher'
)
conflicts=('elegoo-slicer-bin')
options=('!debug' '!lto')
source=(
  "ElegooSlicer-$pkgver.tar.gz::https://github.com/elegooofficial/ElegooSlicer/archive/refs/tags/v$pkgver.tar.gz"
  "lan_service_web.zip::https://github.com/ELEGOO-3D/elegoo-fdm-web/releases/download/20260625/lan_service_web.zip"
  "cloud_service_web.zip::https://github.com/ELEGOO-3D/elegoo-fdm-web/releases/download/20260625/cloud_service_web.zip"
  "boost-cmake45.patch"
  "curl-docs.patch"
  "elegoolink-fixes.patch"
  "elegoo-slicer.sh"
)
noextract=('lan_service_web.zip' 'cloud_service_web.zip')
sha256sums=(
  '787563f97871b0ec9751d34e3b7f6fa8318dba00f8011ec0637cd458b06c76f9'
  '4a30bb542e135dfb9d8b6df7f1f0cfc6afe29b2ac7d05c1e0f02ad4611e86266'
  '11e0b89c8650c8aa6f36ec16ee973e84e637567617a0c9c18108d7fce0c2989a'
  'fe5e981646710f3c252a947c87af701f29a11695fd26ea5eade91d47876f8d86'
  '1c358f61d145b8f6b4732308c75abddc026170ce43f8636e27764725c9794eaf'
  '89838aa63c4d3631542de03373e6fee8d2cb0c833d7b3011046d07f1915d8c7a'
  'b9580dd7c20c920463f77a544e11bf263b48ec9d9b50d08abcac95d0f0ad3a1c'
)

prepare() {
  cd "ElegooSlicer-$pkgver"

  # Upstream fetches these with scripts/download_web_dep.sh (-w). Ship them as
  # pinned sources instead so the package build has no extra moving parts.
  install -d resources/plugins/elegoolink/web
  rm -rf resources/plugins/elegoolink/web/lan_service_web \
         resources/plugins/elegoolink/web/cloud_service_web
  unzip -q "$srcdir/lan_service_web.zip" \
    -d resources/plugins/elegoolink/web/lan_service_web
  unzip -q "$srcdir/cloud_service_web.zip" \
    -d resources/plugins/elegoolink/web/cloud_service_web

  # Boost 1.84's libs/*/CMakeLists.txt call source_group(TREE ...) with files
  # outside the given tree. CMake < 4.5 ignored that; CMake >= 4.5 makes it a
  # hard error. The calls only affect IDE project grouping, so drop them.
  patch -Np1 -i "$srcdir/boost-cmake45.patch"

  # curl's docs/libcurl/CMakeLists.txt replaces every ".3" in the *full path*
  # with ".md" when generating man pages. Our build path contains ".3.5"
  # (ElegooSlicer-1.5.3.5), which corrupts the path. Man pages are not needed.
  patch -Np1 -i "$srcdir/curl-docs.patch"

  # Pin the ElegooLink revision (upstream follows origin/main) and fix a
  # missing <algorithm> include that newer GCCs no longer pull in transitively.
  patch -Np1 -i "$srcdir/elegoolink-fixes.patch"
}

build() {
  cd "ElegooSlicer-$pkgver"

  # Required for the many bundled projects that still declare old CMake
  # policies (same workaround as build_linux.sh).
  export CMAKE_POLICY_VERSION_MINIMUM=3.5

  # Avoid embedding the absolute build directory in binaries/assertions
  # (makepkg reports packages that contain a reference to $srcdir).
  export CFLAGS="${CFLAGS:+$CFLAGS }-ffile-prefix-map=$srcdir=."
  export CXXFLAGS="${CXXFLAGS:+$CXXFLAGS }-ffile-prefix-map=$srcdir=."

  local jobs mem
  jobs=$(nproc)
  if [[ $MAKEFLAGS =~ -j([0-9]+) ]]; then
    jobs=${BASH_REMATCH[1]}
  fi
  # A single C++ TU can easily need ~2 GiB; keep the build inside RAM.
  mem=$(awk '/MemAvailable/ { printf "%d", $2 / 1024 / 1024 }' /proc/meminfo)
  (( jobs > mem / 2 )) && jobs=$(( mem / 2 ))
  (( jobs < 1 )) && jobs=1
  export CMAKE_BUILD_PARALLEL_LEVEL="$jobs"

  # Mirrors `./build_linux.sh -d` (deps are built single-threaded at the
  # top level; CMAKE_BUILD_PARALLEL_LEVEL parallelises each project).
  cmake -S deps -B deps/build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release
  cmake --build deps/build -j1

  # Mirrors `./build_linux.sh -s` for a Release build, with the FHS layout
  # and install prefix a distribution package needs.
  cmake -S . -B build -G "Ninja Multi-Config" \
    -DSLIC3R_PCH=ON \
    -DSLIC3R_STATIC=1 \
    -DSLIC3R_GTK=3 \
    -DSLIC3R_FHS=1 \
    -DORCA_TOOLS=ON \
    -DBBL_RELEASE_TO_PUBLIC=1 \
    -DBBL_INTERNAL_TESTING=0 \
    -DELEGOO_INTERNAL_TESTING=0 \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_FULL_DATAROOTDIR=/usr/share \
    -DCMAKE_PREFIX_PATH="$PWD/deps/build/ElegooSlicer_dep/usr/local"
  cmake --build build --config Release --target ElegooSlicer

  # Compile the .po translations into resources/i18n/*/*.mo, which are
  # installed with the rest of the resources.
  ./scripts/run_gettext.sh
}

package() {
  cd "ElegooSlicer-$pkgver"

  DESTDIR="$pkgdir" cmake --install build --config Release

  # Keep the real binary and its private shared libraries out of /usr/bin and
  # launch them through the wrapper (Desktop Entry still calls elegoo-slicer).
  install -d "$pkgdir/usr/lib/$pkgname"
  mv "$pkgdir/usr/bin/elegoo-slicer" "$pkgdir/usr/lib/$pkgname/"
  if [[ -d "$pkgdir/usr/bin/crashpad" ]]; then
    mv "$pkgdir/usr/bin/crashpad" "$pkgdir/usr/lib/$pkgname/"
  fi
  for _lib in libaosl.so libagora_rtm_sdk.so; do
    if [[ -f "$pkgdir/usr/bin/$_lib" ]]; then
      mv "$pkgdir/usr/bin/$_lib" "$pkgdir/usr/lib/$pkgname/"
    fi
  done

  install -Dm755 "$srcdir/elegoo-slicer.sh" "$pkgdir/usr/bin/elegoo-slicer"

  # Upstream installs LICENSE.txt into the prefix root (/usr/LICENSE.txt).
  install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  rm -f "$pkgdir/usr/LICENSE.txt"
}
