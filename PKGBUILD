# Maintainer: Robert Zhou <meep dot aur at meepzh dot com>

pkgname=openrv-git
pkgver=5.0.0.r830.a3d792c
pkgrel=1
pkgdesc="aka Open RV, an image and sequence viewer for VFX and animation artists"
arch=('x86_64')
url='https://github.com/AcademySoftwareFoundation/OpenRV'
license=('Apache-2.0' 'LicenseRef-custom')
depends=('alsa-lib' 'libaio' 'mesa' 'tk' 'tcsh' 'opencl-icd-loader' 'glu' 'nss'
         'libxcomposite' 'libxcursor' 'xcb-util-keysyms' 'libxrandr' 'libva'
         'xcb-util-wm' 'xcb-util-renderutil' 'libxkbcommon-x11' 'libvdpau' 'libxtst'
         'libnsl' 'xcb-util-image' 'libcups' 'libpulse')
makedepends=('cmake>=3.27'  # From OpenRV CMakeLists.txt
             'git'
             'opencl-headers'
             'nasm'
             'python-pip'
             'meson'
             'patchelf'
             'ninja'  # Include it by default as it is the default generator in multiple places
             'rust'  # Builds Python cryptography/pydantic
             '7zip'  # qt6.cmake uses 7z to extract QtWebEngine if missing from ~/Qt
            )
provides=('openrv')
options=(!strip
         !lto  # -flto breaks FFmpeg and Python configures
        )
source=('git+https://github.com/AcademySoftwareFoundation/OpenRV.git'
        'git+https://github.com/shotgunsoftware/openrv-WFObj.git'
        'git+https://github.com/shotgunsoftware/openrv-pub.git'
        'git+https://github.com/AcademySoftwareFoundation/OpenRV-annotation.git'
        'python3.patch'
        'pyside6.patch')
b2sums=('SKIP'
        'SKIP'
        'SKIP'
        'SKIP'
        'eed5fc19e50106369bd843dfe4aaccfd148df65953293a8c61a9c38f8cc4c1bbd1dfd289482a340ea4f1a32d2008f2106510cbc7aacabe9cf63c674f558e6e3e'
        '1d22a4e6de6e72a97c2bd3792722adac37461b8f4623e379bcdf6981781a179692446b8181c1dcefed1090f26cd50dec0aa55d9b1d5d5925e80b2a95d3375079')

pkgver() {
  cd OpenRV
  local cmakelistsver
  cmakelistsver=$(awk -F'"' \
    '/^SET\(RV_MAJOR_VERSION/{maj=$2}
     /^SET\(RV_MINOR_VERSION/{min=$2}
     /^SET\(RV_REVISION_NUMBER/{rev=$2}
     END{print maj "." min "." rev}' CMakeLists.txt)
  printf "%s.r%s.%s" "$cmakelistsver" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

_find_qt_home() {
  local qt_arch="gcc_64"
  local qt_version="6.8.3"  # CY2026 requires Qt 6.8.3
  local qt_home
  # Search ~/Qt*/6.8.* for newest gcc_64 directory.
  qt_home=$(find ~/Qt*/6.8.* -maxdepth 4 -type d -path "*/$qt_arch" 2>/dev/null | sort -V | tail -n 1 || true)
  if [ -z "$qt_home" ]; then
    # Fall back to Qt downloaded by aqtinstall in $srcdir.
    qt_home=$(find "$srcdir/Qt/$qt_version" -maxdepth 4 -type d -path "*/$qt_arch" 2>/dev/null | sort -V | tail -n 1 || true)
  fi
  printf '%s' "$qt_home"
}

prepare() {
  cd OpenRV

  # OpenRV pins an openrv-pub commit not on main yet.
  # Allow git to fetch it by hash from the mirror.
  git -C "$srcdir/openrv-pub" config uploadpack.allowAnySHA1InWant true

  git submodule init
  git config submodule.src/lib/files/WFObj.url "$srcdir/openrv-WFObj"
  git config submodule.src/pub.url "$srcdir/openrv-pub"
  git config submodule.src/lib/geometry/twkpaint-src.url "$srcdir/OpenRV-annotation"
  git -c protocol.file.allow=always submodule update

  # Use lib instead of lib64
  sed -i "s/lib64/lib/g" src/build/make_openssl.py
  sed -i '/-rpath/a\        configure_args.append("--libdir=lib")' src/build/make_openssl.py
  sed -i '/EXTERNALPROJECT_ADD(/i LIST(APPEND _configure_options "-DCMAKE_INSTALL_LIBDIR:STRING=lib")\n' cmake/dependencies/build/jpegturbo.cmake

  # Fix build errors from using Arch's GCC 16 package. CY2026 uses GCC 14.
  # Disable speculative devirtualization to fix: undefined reference to `vtable for google_breakpad::FastSourceLineResolver::Module'
  sed -i 's|CONFIGURE_COMMAND \${_source_dir}/configure|CONFIGURE_COMMAND \${CMAKE_COMMAND} -E env "CXXFLAGS=\$ENV{CXXFLAGS} -fno-devirtualize-speculatively" \${_source_dir}/configure|' cmake/dependencies/breakpad.cmake
  # Avoid going above AVX2 to avoid: attribute 'target' argument 'evex512' is unknown
  patch --forward --strip=1 --input="$srcdir/python3.patch"
  # Force include cstdint to resolve uint16_t declaration
  sed -i '/FILE(MAKE_DIRECTORY "\${_build_dir}")/i STRING(APPEND _ocio_cache_content "set(yaml-cpp_CXX_FLAGS \\"-include cstdint\\" CACHE STRING \\"\\" FORCE)\\n")' cmake/dependencies/ocio.cmake

  # Fix build errors that occur on Arch
  patch --forward --strip=1 --input="$srcdir/pyside6.patch"  # Use internal shiboken of matching version
  sed -i '/FILE(MAKE_DIRECTORY "\${_build_dir}")/i STRING(APPEND _ocio_cache_content "set(CMAKE_DISABLE_FIND_PACKAGE_yaml-cpp ON CACHE BOOL \\"\\" FORCE)\\n")' cmake/dependencies/ocio.cmake  # Build its own yaml-cpp
  sed -i 's/char\* tagList = \&/char\* tagList = (char*)\&/g' src/pub/FTGL/FTVectoriser.cpp
  sed -i '/TwkGLFMesa/d' src/lib/graphics/CMakeLists.txt  # Requires OSMesa, only available in mesa-amber
  sed -i '/(MovieRV)/d' src/lib/image/CMakeLists.txt  # Software-based MovieRV uses TwkGLFMesa
  sed -i '/rvio_sw/d' src/bin/imgtools/CMakeLists.txt  # rvio_sw uses MovieRV

  # Options
  # sed -i '/(NON_FREE_ENCODERS_TO_DISABLE/a "nvenc"' cmake/dependencies/ffmpeg.cmake  # Uncomment if not using nvidia
  # sed -i '/"aac"/d' cmake/dependencies/ffmpeg.cmake  # Re-enable non-free aac in ffmpeg

  # Update rvcmds.sh to be non-interactive
  sed -i '/^[[:space:]]*__rv_install_precommit_hooks$/d' rvcmds.sh  # Skip precommit hook install as it will fail
  sed -i -E "s/^alias ([a-zA-Z0-9_]+)='(.+)'/\1() { \2 \"\$@\"; }/" rvcmds.sh  # Convert aliases to functions that we can call here
}

build() {
  cd OpenRV
  export RV_VFX_PLATFORM="CY2026"  # Avoid interactive prompt
  export CMAKE_POLICY_VERSION_MINIMUM=3.5  # Allow Arch's CMake 4.x to configure sub-projects with < 3.5 minimums like jpegturbo

  python -m venv .venv
  source .venv/bin/activate

  # Locate or download Qt 6.8.3, mirroring Dockerfile.Linux-Rocky9-CY2026
  local qt_version="6.8.3"  # CY2026 requires Qt 6.8.3
  local qt_arch="gcc_64"  # For Linux x86_64
  local qt_home
  qt_home=$(_find_qt_home)
  if [ -z "$qt_home" ]; then
    # Download Qt via aqtinstall if not already installed
    # Thank you michimussato for the suggestion!
    if ! pip show aqtinstall &> /dev/null; then
      pip install aqtinstall
    fi
    local qt_modules="debug_info qt3d qt5compat qtcharts qtconnectivity qtdatavis3d qtgrpc qthttpserver \
                      qtimageformats qtlanguageserver qtlocation qtlottie qtmultimedia qtnetworkauth qtpdf \
                      qtpositioning qtquick3d qtquick3dphysics qtquickeffectmaker qtquicktimeline \
                      qtremoteobjects qtscxml qtsensors qtserialbus qtserialport qtshadertools qtspeech \
                      qtvirtualkeyboard qtwaylandcompositor qtwebchannel qtwebengine qtwebsockets qtwebview"
    local qt_archives="icu qtbase qtdeclarative qtsvg qttools qttranslations qtwayland"
    # Qt 6.7+ uses "linux_gcc_64" in aqt, extracted to "gcc_64"
    python -m aqt install-qt linux desktop "$qt_version" "linux_$qt_arch" -O "$srcdir/Qt" \
      -m ${qt_modules} \
      --archives ${qt_archives}
    qt_home="$srcdir/Qt/$qt_version/$qt_arch"
  fi

  unset VIRTUAL_ENV  # Clear venv env var that will try to run deactivate unnecessarily and fail
  export QT_HOME="$qt_home"
  source rvcmds.sh
  rvbootstrap
}

check() {
  cd OpenRV
  export RV_VFX_PLATFORM="CY2026"  # Avoid interactive prompt
  export QT_QPA_PLATFORM=offscreen  # Allow running on non-GUI environments

  # Pass QT_HOME to avoid missing Qt errors
  local qt_home
  qt_home=$(_find_qt_home)
  unset VIRTUAL_ENV  # Clear venv env var that will try to run deactivate unnecessarily and fail
  export QT_HOME="$qt_home"
  source rvcmds.sh
  rvtest --exclude-regex "ALSASafeAudioModule"  # ALSASafe uses Rv::Options, skip to avoid undefined symbol: _ZN2Rv7Options13sharedOptionsEv
}

package() {
  cd OpenRV
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  mkdir -p "$pkgdir/opt/openrv"

  export RV_VFX_PLATFORM="CY2026"  # Avoid interactive prompt
  # Pass QT_HOME to avoid missing Qt errors
  local qt_home
  qt_home=$(_find_qt_home)
  unset VIRTUAL_ENV  # Clear venv env var that will try to run deactivate unnecessarily and fail
  export QT_HOME="$qt_home"
  source rvcmds.sh
  export RV_INST_DIR="$pkgdir/opt/openrv"  # Set var used by rvinst after sourcing rvcmds resets it
  rvinst
}
