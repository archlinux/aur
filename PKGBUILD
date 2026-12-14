# Maintainer: Christoph Brill <aur@christophbrill.de>

pkgname=safe-c
pkgver=0.5.13
pkgrel=1
pkgdesc='C and C++ with compile-time memory safety checks (safecc, safec++), built from source'
arch=('x86_64' 'aarch64')
url='https://safe-c-project.github.io'
license=('Apache-2.0 WITH LLVM-exception')
depends=('glibc' 'gcc-libs' 'zlib' 'zstd' 'xz' 'linux-api-headers')
makedepends=('cmake' 'ninja' 'clang' 'lld' 'python')
provides=("$pkgname=$pkgver")
conflicts=("$pkgname-bin")
options=('!lto' '!debug' 'staticlibs')
_tag="$pkgname-v$pkgver"
source=("$pkgname-$pkgver.tar.gz::https://github.com/safe-c-project/safe-c/archive/refs/tags/$_tag.tar.gz")
sha256sums=('000ca356d1e9780870a6249df7c02ce0b582a8dc987120caf3980225eb2d6327')

# Mirrors the Linux job of .github/workflows/safe-c.yml upstream, so the result
# has the same layout as the official release package. The release package is
# relocatable (safecc, safec++ and clang find their headers and runtimes
# relative to themselves), so the tree is kept intact and only the entry
# points are linked onto PATH.

build() {
  cd "$srcdir/$pkgname-$_tag"

  # Compiler-wide flags from makepkg are not wanted for LLVM itself.
  unset CFLAGS CXXFLAGS LDFLAGS

  # HAS_WERROR_GLOBAL_CTORS=OFF: with a current clang, LLVM turns on
  # -Werror=global-constructors, which this fork's lib/MCCAS cl::opt globals
  # trip over. Upstream CI uses an older clang where the flag is not applied.

  cmake -G Ninja -S llvm -B build \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_C_COMPILER=clang \
    -DCMAKE_CXX_COMPILER=clang++ \
    -DLLVM_USE_LINKER=lld \
    -DHAS_WERROR_GLOBAL_CTORS=OFF \
    -DCLANG_VENDOR="Safe C $pkgver" \
    -DLLVM_ENABLE_PROJECTS='clang;clang-tools-extra;lld' \
    -DLLVM_ENABLE_RUNTIMES='compiler-rt;libcxx;libcxxabi;libunwind' \
    -DCLANG_ENABLE_CIR=ON \
    -DLLVM_TARGETS_TO_BUILD='X86;AArch64' \
    -DLLVM_ENABLE_ASSERTIONS=ON \
    -DLLVM_OPTIMIZED_TABLEGEN=ON \
    -DLLVM_INCLUDE_TESTS=OFF \
    -DLLVM_INCLUDE_BENCHMARKS=OFF \
    -DLLVM_INCLUDE_EXAMPLES=OFF \
    -DLLVM_ENABLE_ZLIB=FORCE_ON \
    -DLLVM_ENABLE_ZSTD=FORCE_ON \
    -DLLVM_ENABLE_LIBXML2=OFF \
    -DLLVM_ENABLE_TERMINFO=OFF \
    -DLLVM_ENABLE_LIBEDIT=OFF \
    -DCOMPILER_RT_BUILD_BUILTINS=ON \
    -DCOMPILER_RT_BUILD_CRT=ON \
    -DCOMPILER_RT_BUILD_SANITIZERS=OFF \
    -DCOMPILER_RT_BUILD_XRAY=OFF \
    -DCOMPILER_RT_BUILD_LIBFUZZER=OFF \
    -DCOMPILER_RT_BUILD_PROFILE=OFF \
    -DCOMPILER_RT_BUILD_MEMPROF=OFF \
    -DCOMPILER_RT_BUILD_ORC=OFF \
    -DCOMPILER_RT_BUILD_CTX_PROFILE=OFF \
    -DCOMPILER_RT_INCLUDE_TESTS=OFF \
    -DLIBCXX_ENABLE_SHARED=OFF \
    -DLIBCXXABI_ENABLE_SHARED=OFF \
    -DLIBUNWIND_ENABLE_SHARED=OFF \
    -DLIBCXX_ENABLE_STATIC_ABI_LIBRARY=ON \
    -DLIBCXXABI_USE_LLVM_UNWINDER=ON \
    -DLIBCXXABI_ENABLE_STATIC_UNWINDER=ON \
    -DLIBCXXABI_STATICALLY_LINK_UNWINDER_IN_STATIC_LIBRARY=ON \
    -DLIBCXX_USE_COMPILER_RT=ON \
    -DLIBCXXABI_USE_COMPILER_RT=ON \
    -DLIBUNWIND_USE_COMPILER_RT=ON \
    -DLIBCXX_HARDENING_MODE=fast \
    -DLIBCXX_INCLUDE_TESTS=OFF \
    -DLIBCXXABI_INCLUDE_TESTS=OFF \
    -DLIBUNWIND_INCLUDE_TESTS=OFF

  ninja -C build clang clangd clang-scan-deps lld runtimes
}

check() {
  cd "$srcdir/$pkgname-$_tag"

  # Smoke test with the freshly built tree, assembled the same way as in package().
  local d="$srcdir/check-root"
  _install_tree "$d"

  cd "$d"
  printf '#include <stdio.h>\nint main(void){puts("hi");return 0;}\n' > hello.c
  ./bin/safecc hello.c -o hello
  [ "$(./hello)" = hi ]

  # Safe C must refuse a use after free.
  if ./bin/safecc "$srcdir/$pkgname-$_tag/try/use_after_free.c" -o /dev/null 2>/dev/null; then
    echo 'safecc accepted a use after free'
    return 1
  fi
}

_install_tree() {
  local d=$1
  local t
  cd "$srcdir/$pkgname-$_tag"
  t=$(build/bin/clang -print-target-triple)

  install -d "$d/bin" "$d/lib/$t" "$d/include" \
    "$d/share/safe-c-std" "$d/share/safe-cxx-std" "$d/share/safe-c-types"

  install -m755 build/bin/clang "$d/bin/clang"
  install -m755 build/bin/clangd "$d/bin/clangd"
  install -m755 build/bin/clang-scan-deps "$d/bin/clang-scan-deps"
  install -m755 build/bin/lld "$d/bin/ld.lld"
  ln -s clang "$d/bin/clang-safe-c"
  ln -s clang "$d/bin/clang++"
  install -m755 clang/utils/safe-c/safecc "$d/bin/safecc"
  install -m755 clang/utils/safe-cxx/safec++ "$d/bin/safec++"

  install -m644 safe-c-std/*.h "$d/share/safe-c-std/"
  cp -R safe-cxx-std/safe "$d/share/safe-cxx-std/"
  # Headers only, at their paths (libavutil/frame.h), not the tests.
  (cd safe-c-types && find . -name '*.h' -not -path './tests/*' | tar cf - -T -) |
    (cd "$d/share/safe-c-types" && tar xf -)

  cp -R build/lib/clang "$d/lib/"
  cp -R build/include/c++ "$d/include/"
  cp -R build/include/$t "$d/include/"
  install -m644 build/lib/$t/libc++.a build/lib/$t/libc++abi.a build/lib/$t/libunwind.a "$d/lib/$t/"

  cp -R try "$d/try"
  install -m644 README.md "$d/README.md"
}

package() {
  _install_tree "$pkgdir/usr/lib/$pkgname"

  install -d "$pkgdir/usr/bin"
  ln -s /usr/lib/$pkgname/bin/safecc "$pkgdir/usr/bin/safecc"
  ln -s /usr/lib/$pkgname/bin/safec++ "$pkgdir/usr/bin/safec++"

  cd "$srcdir/$pkgname-$_tag"
  install -Dm644 LICENSE.TXT "$pkgdir/usr/share/licenses/$pkgname/LICENSE.TXT"
}
