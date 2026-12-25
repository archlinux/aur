# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=llvm14
pkgver=14.0.6
pkgrel=3
pkgdesc='LLVM and Clang 14 built from source with a shared libLLVM'
arch=('x86_64')
url='https://llvm.org/'
license=('Apache-2.0 WITH LLVM-exception')
depends=('glibc' 'libedit' 'libgcc' 'libpfm' 'libstdc++' 'libxml2' 'ncurses' 'perl' 'zlib')
optdepends=('python: for scan-view, scan-build-py and git-clang-format'
            'python-yaml: for opt-viewer'
            'python-pygments: for opt-viewer')
makedepends=('binutils' 'clang' 'cmake' 'ninja' 'python')
provides=("llvm14=$pkgver" "clang14=$pkgver")
conflicts=('clang14' 'llvm14-bin')
options=('staticlibs' '!lto')
source=("llvm-project-${pkgver}.src.tar.xz::https://github.com/llvm/llvm-project/releases/download/llvmorg-${pkgver}/llvm-project-${pkgver}.src.tar.xz")
sha256sums=('8b3cfd7bc695bd6cea0f37f53f0981f34f87496e79e2529874fd03a2f9dd3a8a')

latestver() {
    curl -fsSL 'https://api.github.com/repos/llvm/llvm-project/git/matching-refs/tags/llvmorg-14.' |
        jq -r '.[].ref' | sed -nE 's|^refs/tags/llvmorg-(14\.[0-9]+\.[0-9]+)$|\1|p' | sort -V | tail -1
}

prepare() {
    # LLVM 14 assumed <cstdint> arrived transitively; newer libstdc++ does not.
    local header
    for header in \
        "$srcdir/llvm-project-${pkgver}.src/llvm/include/llvm/ADT/SmallVector.h" \
        "$srcdir/llvm-project-${pkgver}.src/llvm/lib/Target/X86/MCTargetDesc/X86MCTargetDesc.h"; do
        grep -q '^#include <cstdint>' "$header" || sed -i '1i #include <cstdint>' "$header"
    done

    # llvm-config bakes the build tree into its binary; point the roots at the
    # installed prefix so the package carries no builder path.
    local llvm_config_cmake="$srcdir/llvm-project-${pkgver}.src/llvm/tools/llvm-config/CMakeLists.txt"
    sed -i -e 's|^set(LLVM_SRC_ROOT .*|set(LLVM_SRC_ROOT /usr/lib/llvm14)|' \
           -e 's|^set(LLVM_OBJ_ROOT .*|set(LLVM_OBJ_ROOT /usr/lib/llvm14/build)|' \
        "$llvm_config_cmake"
    grep -q '^set(LLVM_SRC_ROOT /usr/lib/llvm14)$' "$llvm_config_cmake"

    # Python 3.12 removed the imp module; scan-view imports it without using it.
    # Python 3 moved the builtin reload() to importlib.
    local scan_view="$srcdir/llvm-project-${pkgver}.src/clang/tools/scan-view"
    sed -i '/^import imp$/d' "$scan_view/bin/scan-view"
    sed -i '/^import re$/a from importlib import reload' "$scan_view/share/ScanView.py"
    grep -q '^from importlib import reload$' "$scan_view/share/ScanView.py"

    # The bundled libscanbuild/libear must win over a system clang's copy in
    # site-packages, which otherwise shadows it because the scripts append
    # their own lib directory to sys.path.
    local scan_build_script
    for scan_build_script in \
        "$srcdir/llvm-project-${pkgver}.src/clang/tools/scan-build-py/bin/scan-build" \
        "$srcdir/llvm-project-${pkgver}.src/clang/tools/scan-build-py/bin/analyze-build" \
        "$srcdir/llvm-project-${pkgver}.src/clang/tools/scan-build-py/bin/intercept-build" \
        "$srcdir/llvm-project-${pkgver}.src/clang/tools/scan-build-py/libexec/"*; do
        sed -i 's|sys.path.append(|sys.path.insert(0, |' "$scan_build_script"
        grep -q 'sys.path.insert(0, ' "$scan_build_script"
    done
}

build() {
    # LLVM 14 predates GCC 14; clang avoids its header regressions.
    export CC=clang
    export CXX=clang++
    # The source path otherwise ends up in __FILE__, assertion strings and
    # template diagnostics stored in the binaries.
    CFLAGS+=" -ffile-prefix-map=${srcdir}/="
    CXXFLAGS+=" -ffile-prefix-map=${srcdir}/="
    cmake -S "$srcdir/llvm-project-${pkgver}.src/llvm" -B "$srcdir/build" -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr/lib/llvm14 \
        -DLLVM_APPEND_VC_REV=OFF \
        -DLLVM_BINUTILS_INCDIR=/usr/include \
        -DLLVM_BUILD_LLVM_DYLIB=ON \
        -DCLANG_LINK_CLANG_DYLIB=ON \
        -DLLVM_LINK_LLVM_DYLIB=ON \
        -DLLVM_ENABLE_PROJECTS='clang' \
        -DLLVM_ENABLE_BINDINGS=OFF \
        -DLLVM_ENABLE_EH=OFF \
        -DLLVM_ENABLE_RTTI=OFF \
        -DLLVM_HOST_TRIPLE="$CHOST" \
        -DLLVM_TARGETS_TO_BUILD='X86' \
        -DLLVM_INCLUDE_EXAMPLES=OFF \
        -DLLVM_INCLUDE_TESTS=OFF \
        -DLLVM_INCLUDE_BENCHMARKS=OFF \
        -DLLVM_INSTALL_UTILS=ON
    ninja -C "$srcdir/build"
}

check() {
    local bin="$srcdir/build/bin"
    local source="$srcdir/llvm-project-${pkgver}.src"
    [[ $("$bin/llvm-config" --version) == "$pkgver" ]]
    [[ $("$bin/llvm-config" --shared-mode) == shared ]]
    [[ $("$bin/llvm-config" --libs) == '-lLLVM-14' ]]
    "$bin/clang" --version

    printf 'int main(void) { return 0; }\n' > "$srcdir/hello.c"
    "$bin/clang" "$srcdir/hello.c" -o "$srcdir/hello"
    "$srcdir/hello"

    # LLVM 14's clang cannot compile libstdc++ 16 headers, so exercise the C++
    # API with the system compiler against the freshly built library.
    printf '#include "llvm/IR/LLVMContext.h"\n#include "llvm/IR/Module.h"\nint main() { llvm::LLVMContext c; llvm::Module m("m", c); return m.empty() ? 0 : 1; }\n' > "$srcdir/link-test.cpp"
    clang++ -std=c++14 -fno-exceptions -fno-rtti \
        -I"$source/llvm/include" -I"$srcdir/build/include" \
        "$srcdir/link-test.cpp" -o "$srcdir/link-test" \
        -L"$srcdir/build/lib" -lLLVM-14
    LD_LIBRARY_PATH="$srcdir/build/lib" "$srcdir/link-test"

    python3 "$source/clang/tools/scan-view/bin/scan-view" --help > /dev/null
}

package() {
    DESTDIR="$pkgdir" ninja -C "$srcdir/build" install

    # libLLVM-14.so is linked by external programs (PANDA) that carry no RUNPATH
    # of their own, so it belongs in the default loader path. The llvm14 tree
    # keeps a symlink so -L on /usr/lib/llvm14/lib and the exported CMake
    # targets still resolve.
    install -d "$pkgdir/usr/lib"
    mv "$pkgdir/usr/lib/llvm14/lib/libLLVM-14.so" "$pkgdir/usr/lib/"
    ln -s ../../libLLVM-14.so "$pkgdir/usr/lib/llvm14/lib/libLLVM-14.so"

    install -d "$pkgdir/usr/bin"
    local binary name
    for binary in "$pkgdir/usr/lib/llvm14/bin/"*; do
        name=${binary##*/}
        [[ $name == *-14 ]] && continue
        ln -s "../lib/llvm14/bin/$name" "$pkgdir/usr/bin/$name-14"
    done

    install -Dm644 "$srcdir/llvm-project-${pkgver}.src/llvm/LICENSE.TXT" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE.TXT"
    install -Dm644 "$srcdir/llvm-project-${pkgver}.src/clang/LICENSE.TXT" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE-clang.TXT"
}
