pkgbase="musepack-git"
pkgname=('libmpcdec-git' 'musepack-tools-git')
pkgver=47f5abd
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

  #patch -p1 < "$srcdir/musepack-fixes.patch"

  #sed -i 's/m->SCF_Index_L/(const int (*)[3]) m->SCF_Index_L/' libmpcpsy/ans.c
  #sed -i 's/m->SCF_Index_R/(const int (*)[3]) m->SCF_Index_R/' libmpcpsy/ans.c

  #sed -i 's/target_link_libraries(mpcdec_cmd mpcdec)/target_link_libraries(mpcdec_cmd mpcdec_shared)/' mpcdec/CMakeLists.txt
  #sed -i 's/target_link_libraries(mpccut mpcdec)/target_link_libraries(mpccut mpcdec_shared)/' mpccut/CMakeLists.txt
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

  find . -type f -name "libmpcdec.so*" -exec install -Dm755 {} "$pkgdir/usr/lib/{}" \;

  install -d "$pkgdir/usr/include/mpc"
  cp -r include/mpc/* "$pkgdir/usr/include/mpc/"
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
  install -Dm755 wavcmp/wavcmp "$pkgdir/usr/bin/wavcmp"
}
