pkgbase="musepack-git"
pkgname=('libmpcdec-git' 'musepack-tools-git')
pkgver=47f5abd
epoch=1
pkgrel=1
pkgdesc="Musepack SV8 encoder/decoder(git version)"
arch=('x86_64')
url="https://github.com/tatsuz/musepack"
license=('LGPL')
makedepends=('git' 'cmake' 'make')
source=("git+https://github.com/tatsuz/musepack.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/musepack"
  git describe --tags --long --always | sed -E 's/^v//; s/([^-]*-g)/r\1/; s/-/./g'
}

prepare() {
  cd "$srcdir/musepack"

  # build static libraries
  sed -i '/add_library(mpcenc_static STATIC /a\
    add_library(mpcenc_shared SHARED analy_filter.c bitstream.c encode_sv7.c huffsv7.c quant.c ${libmpc_SOURCE_DIR}/common/crc32.c)\
    set_target_properties(mpcenc_shared PROPERTIES OUTPUT_NAME mpcenc POSITION_INDEPENDENT_CODE ON)
    ' libmpcenc/CMakeLists.txt

  # Add shared psychoacoustics library
  sed -i '/add_library(mpcpsy_static STATIC /a\
    add_library(mpcpsy_shared SHARED ans.c cvd.c fft4g.c fft_routines.c profile.c psy.c psy_tab.c ${libmpc_SOURCE_DIR}/common/fastmath.c)\
    set_target_properties(mpcpsy_shared PROPERTIES OUTPUT_NAME mpcpsy POSITION_INDEPENDENT_CODE ON)
    ' libmpcpsy/CMakeLists.txt
}

build() {
  cd "$srcdir/musepack"

  BASE_CFLAGS="-O3 -march=native -mtune=native \
  -falign-functions=32 -falign-loops=32 \
  -fno-math-errno -fno-trapping-math \
  -fno-semantic-interposition \
  -fomit-frame-pointer -fno-plt \
  -pipe -flto -Wall -Wno-unused \
  -fstrict-aliasing -fno-rtti -fno-exceptions \
  -fmerge-all-constants -ffunction-sections \
  -fdata-sections \
  -ftrivial-auto-var-init=zero \
  -fstack-protector-strong -fstack-clash-protection -fcf-protection \
  -fstrict-flex-arrays=3 \
  -Wp,-D_FORTIFY_SOURCE=3"

  # C++ flags
  BASE_CXXFLAGS="$BASE_CFLAGS"

  # Complete linker hardening
  BASE_LDFLAGS="-Wl,--icf=safe -Wl,--gc-sections -Wl,-O3 -Wl,-z,relro -Wl,-z,now -Wl,-z,noexecstack -Wl,-z,separate-code -flto -fno-plt"

  # Clang-only flags
  CLANG_EXTRA_CFLAGS="-fstrict-vtable-pointers -fno-asynchronous-unwind-tables"
  CLANG_EXTRA_CXXFLAGS="-fstrict-vtable-pointers"
  CLANG_EXTRA_LDFLAGS="-fuse-ld=lld"

  # Detect compiler
  if command -v clang >/dev/null 2>&1; then
      export CC=clang
      export CXX=clang++
      export AR=llvm-ar
      export RANLIB=llvm-ranlib
      export CFLAGS="$BASE_CFLAGS $CLANG_EXTRA_CFLAGS"
      export CXXFLAGS="$BASE_CXXFLAGS $CLANG_EXTRA_CXXFLAGS"
      export LDFLAGS="$BASE_LDFLAGS $CLANG_EXTRA_LDFLAGS"
  else
      export CC=gcc
      export CXX=g++
      export CFLAGS="$BASE_CFLAGS"
      export CXXFLAGS="$BASE_CXXFLAGS"
      export LDFLAGS="$BASE_LDFLAGS"
  fi

  cmake -DSHARED=ON \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
        -Wno-author .

  make -j$(nproc)
}

package_libmpcdec-git() {
  pkgdesc="Musepack decoding library (git version)"
  depends=('glibc')
  conflicts=('libmpcdec' 'libmpcdec-znver4-git')
  provides=('libmpcdec' 'libmpcdec.so')

  cd "$srcdir/musepack"

  for lib in mpcdec mpcenc mpcpsy; do
      install -Dm755 "$srcdir/musepack/lib$lib/lib$lib.so" \
          "$pkgdir/usr/lib/lib$lib.so.7.0.1"

      ln -sf "lib$lib.so.7.0.1" "$pkgdir/usr/lib/lib$lib.so.7"
      ln -sf "lib$lib.so.7" "$pkgdir/usr/lib/lib$lib.so"
  done

  install -d "$pkgdir/usr/include/mpc"
  cp -r include/mpc/* libmpcpsy/libmpcpsy.h libmpcenc/libmpcenc.h "$pkgdir/usr/include/mpc/"
}

package_musepack-tools-git() {
  pkgdesc="Musepack SV8 encoder/decoder tools (git version, universal)"
  depends=('glibc' 'libmpcdec-git')
  conflicts=('musepack-tools' 'musepack-tools-znver4-git')
  provides=('musepack-tools' 'musepack')

  cd "$srcdir/musepack"

  install -Dm755 mpcenc/mpcenc "$pkgdir/usr/bin/mpcenc"
  install -Dm755 mpcdec/mpcdec "$pkgdir/usr/bin/mpcdec"
  install -Dm755 mpccut/mpccut "$pkgdir/usr/bin/mpccut"
  install -Dm755 mpcchap/mpcchap "$pkgdir/usr/bin/mpcchap"
  install -Dm755 mpc2sv8/mpc2sv8 "$pkgdir/usr/bin/mpc2sv8"
  install -Dm755 mpcgain/mpcgain "$pkgdir/usr/bin/mpcgain"
  install -Dm755 wavcmp/wavcmp "$pkgdir/usr/bin/wavcmp"
}
