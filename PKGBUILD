pkgname=mingw-w64-qt-installer-framework
pkgver=4.11.0
pkgrel=1
pkgdesc='Qt Installer Framework installerbase template binary for Windows (mingw-w64)'
arch=('any')
url='https://github.com/qtproject/installer-framework'
license=('GFDL-1.3-no-invariants-only' 'LicenseRef-Qt-Commercial')
makedepends=('mingw-w64-gcc'
             'mingw-w64-qt6-base-static'
             'mingw-w64-qt6-declarative-static'
             'mingw-w64-qt6-5compat-static'
             'mingw-w64-qt6-tools-static'
             'mingw-w64-zlib'
             'mingw-w64-bzip2'
             'mingw-w64-xz'
             'mingw-w64-brotli'
             'qt6-tools')
optdepends=('qt-installer-framework: binarycreator to create Windows installers with this template')
options=('!buildflags' '!strip' 'staticlibs')
source=("https://github.com/qtproject/installer-framework/archive/${pkgver}.tar.gz"
        'mingw-installerbase.patch')
sha256sums=('4d94aa8d4d46877d37b11cee2fd2c661b5cb10378f4a932d4511187394ac4614'
            'b86d37e9decdba8ccd7dd7dc8146dfb4931997b38acbfc3b8a3a43c00010570b')

_mingw_prefix=/usr/x86_64-w64-mingw32
_static_prefix="${MINGW_STATIC_PREFIX:-/usr/x86_64-w64-mingw32/static}"

prepare() {
  cd "installer-framework-${pkgver}"
  patch -p1 -i "${srcdir}/mingw-installerbase.patch"
  # MinGW libarchive config derived from the bundled MSVC one:
  # mode_t/pid_t/ssize_t come from <sys/types.h> under MinGW-w64.
  mkdir -p src/libs/3rdparty/libarchive/config/mingw
  sed -e 's|^#define mode_t unsigned short|/* #undef mode_t */|' \
      -e 's|^#define pid_t int|/* #undef pid_t */|' \
      -e 's|^#define ssize_t int64_t|/* #undef ssize_t */|' \
      -e 's|^/\* #undef HAVE_DECL_SSIZE_MAX \*/|#define HAVE_DECL_SSIZE_MAX 1|' \
      src/libs/3rdparty/libarchive/config/win/config.h \
      > src/libs/3rdparty/libarchive/config/mingw/config.h
}

build() {
  cd "installer-framework-${pkgver}/src"

  # The win32-g++ qmake spec expects plain g++/gcc/... (MSYS2-style PATH);
  # provide them as symlinks to the Arch MinGW-w64 toolchain.
  mkdir -p "${srcdir}/mingwbin"
  for _t in gcc g++ ar ranlib windres strip objcopy nm; do
    ln -sf "/usr/bin/x86_64-w64-mingw32-${_t}" "${srcdir}/mingwbin/${_t}"
  done
  export PATH="${srcdir}/mingwbin:${PATH}"

  local _static_qmake="${_static_prefix}/lib/qt6/bin/qmake"
  # Static zlib/bzip2/lzma are selected via the IFW_*_LIBRARY overrides
  # instead of editing library names in installerfw.pri.
  local _qmake_args=(CONFIG+=release CONFIG+=static QT+=core5compat
    IFW_ZLIB_LIBRARY="${_mingw_prefix}/lib/libz.a"
    IFW_BZIP2_LIBRARY="${_mingw_prefix}/lib/libbz2.a"
    IFW_LZMA_LIBRARY="${_mingw_prefix}/lib/liblzma.a")

  "${_static_qmake}" "${_qmake_args[@]}" src.pro

  # Generate the sdk Makefile up front to work around two Qt static-link
  # issues in the generated file (both stem from Qt's .prl/lib lists):
  #  - libbrotli*.a is expected in the static prefix; use the system
  #    MinGW-w64 brotli archives instead.
  #  -lgraphite2 must follow -lharfbuzz for GNU ld (Qt lists it before),
  #    so repeat the affected libraries at the end of the link line.
  (cd sdk && "${_static_qmake}" "${_qmake_args[@]}" sdk.pro)
  sed -i "s|${_static_prefix}/lib/libbrotli|${_mingw_prefix}/lib/libbrotli|g" \
    sdk/Makefile.Release
  sed -i '/^LIBS *=/s/$/ -lgraphite2 -lfreetype -lbz2 -lz -lbrotlidec -lbrotlicommon -lpng -lglib-2.0 -lintl -lharfbuzz/' \
    sdk/Makefile.Release

  make
}

package() {
  cd "installer-framework-${pkgver}"
  install -Dm755 bin/installerbase.exe \
    "${pkgdir}${_static_prefix}/lib/qt6/bin/installerbase.exe"
  install -Dm644 LICENSES/BSD-3-Clause.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/BSD-3-Clause.txt"
  install -Dm644 LICENSES/GFDL-1.3-no-invariants-only.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/GFDL-1.3-no-invariants-only.txt"
  install -Dm644 LICENSES/LicenseRef-Qt-Commercial.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/LicenseRef-Qt-Commercial.txt"
  install -Dm644 LICENSES/Qt-GPL-exception-1.0.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/Qt-GPL-exception-1.0.txt"
}
