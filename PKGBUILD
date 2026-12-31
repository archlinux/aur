# Maintainer: Lone_Wolf <lone_wolf@klaas-de-kat.nl>
# Contributor:	blackmoon3  <https://github.com/blacksky3>
# Contributor: yurikoles <root@yurikoles.com>
# Contributor: bearoso <bearoso@gmail.com>
# Contributor: Luchesar V. ILIEV <luchesar%2eiliev%40gmail%2ecom>
# Contributor: Anders Bergh <anders@archlinuxppc.org>
# Contributor: Armin K. <krejzi at email dot com>
# Contributor: Christian Babeux <christian.babeux@0x80.ca>
# Contributor: Jan "heftig" Steffens <jan.steffens@gmail.com>
# Contributor: Evangelos Foutras <evangelos@foutrelis.com>
# Contributor: Hesiod (https://github.com/hesiod)
# Contributor: Roberto Alsina <ralsina@kde.org>
# Contributor: Thomas Dziedzic < gostrc at gmail >
# Contributor: Tomas Lindquist Olsen <tomas@famolsen.dk>
# Contributor: Tomas Wilhelmsson <tomas.wilhelmsson@gmail.com>


pkgbase=llvm-minimal-git
#pkgname=(llvm-minimal-git llvm-libs-minimal-git llvm-minimal-lit-git clang-minimal-git clang-libs-minimal-git compiler-rt-minimal-git)
pkgname=(llvm-minimal-git llvm-libs-minimal-git llvm-minimal-lit-git clang-minimal-git clang-libs-minimal-git compiler-rt-minimal-git)
pkgver=24.0.0_r617235.8ac672c2454d
pkgrel=1
arch=('x86_64')
url="https://llvm.org/"
license=('Apache-2.0 WITH LLVM-exception')
makedepends=(git cmake libffi libedit ncurses libxml2 libxcrypt zstd ninja libstdc++
                python python-build python-installer python-wheel python-setuptools
)
source=("git+https://github.com/llvm/llvm-project.git"
        llvm-minimal-git.conf
)
sha512sums=('SKIP'
            '6a79b99537b74b475e32ec0b9baa2e31e6e375bbed48c8ac8939b322047c2617d37f520d2c2349327e67d73cf06827c9f3dcfcbbf285b347cbdef8e5ff6855ca')

# explicitly disable lto & debug to reduce number of build hangs , resources needed and runtime issues
options=(!lto !debug )
_install_location=/opt/llvm-minimal-git

_llvm_components() {
local target
local include

ninja -C "$srcdir"/_build -t targets | grep -Po 'install-\K.*(?=-stripped:)' | while read -r target; do
    include=1
    case $target in
        llvm-libraries|clang-libraries|distribution)
            include=0
            ;;
        # don't build functionality conflicting with llvm-libs
        LLVMgold)
            include=0
            ;;
        # shared libraries
        LLVM)
            ;;
        # static libraries needed for clang-tblgen
        LLVMDemangle|LLVMSupport|LLVMTableGen)
            ;;
        # testing libraries
        LLVMTestingAnnotations|LLVMTestingSupport)
            ;;
        # exclude static libraries
        LLVM*)
            include=0
            ;;
        # exclude llvm-exegesis (doesn't seem useful without libpfm)
        llvm-exegesis)
            include=0
            ;;
        # belongs to clang's scope
        clang*|findAllSymbols)
            include=0
            ;;
        # also clang's scope, just not clang*-prefixed
        libclang|libclang-headers|libclang-python-bindings|c-index-test|scan-build|scan-build-py|scan-view|bash-autocomplete)
            include=0
        ;;
        # clang/clang-tools-extra tools and man pages, not clang*-prefixed
        offload-arch|amdgpu-arch|nvptx-arch|diagtool|hmaptool|modularize|pp-trace|find-all-symbols|docs-clang-man|docs-clang-tools-man|*-resource-headers)
            include=0
        ;;
        # belongs to lld's/lldb's scope
        lld*|ld.lld|ld64.lld|wasm-ld|lldb*|liblldb*|yaml2macho-core|docs-lldb-man)
            include=0
        ;;
        # belongs to polly's scope
        [Pp]olly*|docs-polly-man)
            include=0
        ;;
        # belongs to bolt's scope
        bolt*|llvm-bolt*|perf2bolt|merge-fdata)
            include=0
        ;;
        # compiler-rt/openmp/offload install directly via their own
        # package_X(); LLVM_ENABLE_RUNTIMES bundles them into one nested
        # CMake sub-build, so invoking any of these from here (even just
        # to exclude the file afterwards) re-triggers that sub-build's
        # own unscoped install step and sweeps in every runtime's
        # COMPONENT-less files (e.g. openmp's libomp.so/libarcher.so/ompd)
        compiler-rt|builtins|runtimes|openmp|offload|libomp*|libarcher*|libompd*|libomptarget*|LLVMOffload)
            include=0
        ;;
        # same reasoning for libc++/libc++abi
        cxx|cxxabi|libcxx*|libc++*|libunwind*)
            include=0
        ;;
        # Anything not covered above is included
        * )
            include=1
    esac
    if [ $include -eq 1 ]; then
        echo $target
    fi
done
}

_clang_components() {
  local target
  local include
  ninja -C "$srcdir"/_build -t targets | grep -Po 'install-\K.*(?=-stripped:)' | while read -r target; do
    include=1
    case $target in
        llvm-libraries|clang-libraries|distribution)
            include=0
        ;;
        clang|clangd|clang-*)
        ;;
        # not clang*-prefixed, but still belong here (libear/libscanbuild,
        # clang's bash completion)
        scan-build|scan-build-py|bash-autocomplete)
        ;;
        libclang|libclang-headers|libclang-python-bindings|c-index-test|scan-view)
        ;;
        offload-arch|amdgpu-arch|nvptx-arch|diagtool|hmaptool|modularize|pp-trace|find-all-symbols|docs-clang-man|docs-clang-tools-man)
        ;;
        *-resource-headers)
        ;;
        clang*)
            include=0
        ;;
        *)
            include=0
        ;;
        # Anything not covered above is explicitly included
        * )
            include=1
    esac
    if [ $include -eq 1 ]; then
        echo $target
    fi
  done
}

_get_distribution_components() {
  { _llvm_components; _clang_components; } | sort -u
}


pkgver() {
    cd llvm-project/cmake/Modules
    
    # This will almost match the output of `llvm-config --version` when the
    # LLVM_APPEND_VC_REV cmake flag is turned on. The only difference is
    # dash being replaced with underscore because of Pacman requirements.
    local _pkgver=$(awk -F 'MAJOR |MINOR |PATCH |)' \
            'BEGIN { ORS="." ; i=0 } \
             /set\(LLVM_VERSION_/ { print $2 ; i++ ; if (i==2) ORS="" } \
             END { print "\n" }' \
             LLVMVersion.cmake)_r$(git rev-list --count HEAD).$(git rev-parse --short HEAD)
    echo "${_pkgver}"
}

build() {
    local cmake_args=(
        -G Ninja
        -D CMAKE_BUILD_TYPE=Release
        -D CMAKE_INSTALL_PREFIX=$_install_location
        -D CMAKE_SKIP_INSTALL_RPATH=YES
        -D LLVM_BINUTILS_INCDIR=$_install_location/include
        -D LLVM_BUILD_LLVM_DYLIB=ON
        -D LLVM_ENABLE_BINDINGS=OFF
        -D LLVM_ENABLE_FFI=ON
        -D LLVM_ENABLE_PROJECTS="clang-tools-extra;clang"
        -D LLVM_ENABLE_RTTI=ON        
        -D LLVM_ENABLE_RUNTIMES="compiler-rt"
        -D LLVM_HOST_TRIPLE=$CHOST
        -D LLVM_INCLUDE_BENCHMARKS=OFF
        -D LLVM_INSTALL_UTILS=ON
        -D LLVM_LINK_LLVM_DYLIB=ON
        -D LLVM_USE_PERF=ON
        -D CLANG_DEFAULT_PIE_ON_LINUX=ON
        -D CLANG_LINK_CLANG_DYLIB=ON
        -D CLANG_ENABLE_CIR=OFF
        -D LLVM_VERSION_SUFFIX=""
        -D LLVM_APPEND_VC_REV=ON
        -D LLVM_TARGETS_TO_BUILD="AMDGPU;X86"
        -D LLVM_INCLUDE_EXAMPLES=OFF
        -D LLVM_BUILD_DOCS=OFF
        -D LLVM_INCLUDE_DOCS=OFF
        -D LLVM_ENABLE_OCAMLDOC=OFF
        -D LLVM_ENABLE_SPHINX=OFF
        -D LLVM_ENABLE_DOXYGEN=OFF
)
    
    cmake -B _build -S "$srcdir"/llvm-project/llvm "${cmake_args[@]}" -Wno-author
    
    pushd _build
    local distribution_components=$(_get_distribution_components | paste -sd\;)
    popd
    test -n "$distribution_components"
    cmake_args+=(-D LLVM_DISTRIBUTION_COMPONENTS="$distribution_components")
    
    cmake -B _build -S "$srcdir"/llvm-project/llvm "${cmake_args[@]}" -Wno-author

    ninja -C _build

    # Include lit for running lit-based tests in other projects
    pushd llvm-project/llvm/utils/lit
    python -m build --wheel --no-isolation
    popd

  }

package_llvm-minimal-git() {
    pkgdesc="Collection of modular and reusable compiler and toolchain technologies, trimmed down git version"
    depends=(llvm-libs-minimal-git="$pkgver-$pkgrel" llvm-minimal-lit-git="$pkgver-$pkgrel" zstd zlib glibc libgcc xz libxml2 libstdc++)

    local t
    for t in $(_llvm_components); do
        DESTDIR="$pkgdir" ninja -C _build install-$t
    done
    
    # The llvm runtime libraries go into llvm-libs-minimal-git
    mkdir -p "$srcdir"/llvm-libs/lib
    mv -f "$pkgdir"/$_install_location/lib/{libLLVM*.so*,libLTO.so.*,libRemarks.so.*} "$srcdir"/llvm-libs/lib
    
    install -Dm644 "$srcdir"/llvm-project/llvm/LICENSE.TXT "$pkgdir"/usr/share/licenses/"$pkgname"/LICENSE.TXT
}

package_llvm-libs-minimal-git() {
    pkgdesc="LLVM runtime libraries, trimmed down trunk version"
    depends=(libgcc zlib libffi libedit libxml2 zstd glibc libstdc++ xz)

    mkdir -p "$pkgdir"/$_install_location
    cp --preserve --recursive "$srcdir"/llvm-libs/* "$pkgdir"/$_install_location/
    
    install -Dm644 llvm-minimal-git.conf "$pkgdir"/etc/ld.so.conf.d/llvm-minimal.git.conf
    install -Dm644 "$srcdir"/llvm-project/llvm/LICENSE.TXT "$pkgdir"/usr/share/licenses/$pkgname/LICENSE.TXT
}


package_llvm-minimal-lit-git() {
    pkgdesc="An LLVM testing tool, trimmed down trunk version"
    arch=('any')
    depends=('python')

    cd llvm-project/llvm/utils/lit
    python -m installer --destdir="$pkgdir" --prefix=$_install_location dist/*.whl
}

_python_optimize() {
  python -m compileall "$@"
  python -O -m compileall "$@"
  python -OO -m compileall "$@"
}

package_clang-minimal-git() {
  pkgdesc='C language family frontend for LLVM (trimmed down git version)'
  depends=(llvm-libs-minimal-git="$pkgver-$pkgrel" clang-libs-minimal-git="$pkgver-$pkgrel" compiler-rt-minimal-git="$pkgver-$pkgrel" libgcc libstdc++ glibc)

    local t
    for t in $(_clang_components); do
        DESTDIR="$pkgdir" ninja -C _build install-$t
    done

    # avoid conflicts with llvm-minimal-git
    rm $pkgdir/$_install_location/bin/llvm-offload-binary
    
    install -Dm644 "$srcdir"/llvm-project/clang/LICENSE.TXT "$pkgdir"/usr/share/licenses/$pkgname/clang-LICENSE.TXT
    
    # Move scanbuild-py into site-packages and install Python bindings
    local site_packages=$(python -c "import site; print(site.getsitepackages()[0])")
    # strip /usr from path
    site_packages=${site_packages#/usr}

    
    install -d "$pkgdir"/$_install_location/$site_packages/
    mv "$pkgdir"/$_install_location/lib/{libear,libscanbuild} "$pkgdir"/$_install_location/$site_packages/
    
    cp -a llvm-project/clang/bindings/python/clang "$pkgdir"/$_install_location/$site_packages/

    # Move analyzer scripts out of libexec folder
    mv "$pkgdir"/$_install_location/libexec/* "$pkgdir"/$_install_location/lib/clang/
    rmdir "$pkgdir"/$_install_location/libexec
    sed -i 's|libexec|lib/clang|' \
        "$pkgdir"$_install_location/bin/scan-build \
        "$pkgdir"/$_install_location/$site_packages/libscanbuild/analyze.py
        
  _python_optimize "$pkgdir"/$_install_location/share "$pkgdir"/$_install_location/$site_packages/

    local bash_completion_destdir="$pkgdir"/$_install_location/share/bash-completion/completions
    install -d $bash_completion_destdir
    mv "$pkgdir"/$_install_location/share/clang/bash-autocomplete.sh "$bash_completion_destdir/clang"
  
    # The runtime libraries, the builtin headers and the Python bindings go into clang-libs
    install -d "$srcdir"/clang-libs/{lib,python,resource}
    mv "$pkgdir"/$_install_location/lib/libclang{,-cpp}.so* "$srcdir"/clang-libs/lib/
    mv "$pkgdir"/$_install_location/lib/clang/${pkgver%%.*}/include "$srcdir"/clang-libs/resource
    mv "$pkgdir"/$_install_location/$site_packages/clang "$srcdir"/clang-libs/python/

    install -Dm644 "$srcdir"/llvm-project/clang/LICENSE.TXT "$pkgdir"/usr/share/licenses/$pkgname/clang-LICENSE.TXT
}

package_clang-libs-minimal-git() {
    pkgdesc="clang runtime libraries, trunk version"
    depends=(llvm-libs-minimal-git="$pkgver-$pkgrel" libgcc libstdc++ glibc)
    
    local site_packages=$(python -c "import site; print(site.getsitepackages()[0])")
    # strip /usr from path
    site_packages=${site_packages#/usr}
    install -d "$pkgdir"/$_install_location/lib/clang/${pkgver%%.*} "$pkgdir"/$_install_location/$site_packages
    cp -P "$srcdir"/clang-libs/lib/* "$pkgdir"/$_install_location/lib/
    cp -a "$srcdir"/clang-libs/resource/include/ "$pkgdir"/$_install_location/lib/clang/${pkgver%%.*}/
    cp -a "$srcdir"/clang-libs/python/clang "$pkgdir/$_install_location/$site_packages/"
    
    
    install -Dm644 "$srcdir"/llvm-project/llvm/LICENSE.TXT "$pkgdir"/usr/share/licenses/$pkgname/LICENSE.TXT
}

_compat_old_resource_dir_symlinks() {
  # compiler-rt's per-target-runtime-dir layout uses unsuffixed names
  # under usr/lib/clang/<ver>/lib/<triple>/ instead of 
  # usr/lib/clang/<ver>/lib/linux/ (e.g. libclang_rt.asan-x86_64.so
  # instead of libclang_rt.asan.so). Symlink the old layout
  local resdir="$pkgdir"/$_install_location/lib/clang/${pkgver%%.*}/lib
  local triple arch entry base stem ext
  install -d "$resdir/linux"
  for triple in x86_64-pc-linux-gnu i386-pc-linux-gnu; do
    [ -d "$resdir/$triple" ] || continue
    arch=${triple%%-*}
    for entry in "$resdir/$triple"/*; do
      [ -f "$entry" ] || continue
      base=$(basename "$entry")
      if [[ $base == *.syms ]]; then
        inner=${base%.syms}
        ext="${inner##*.}.syms"
        stem=${inner%.*}
      else
        ext="${base##*.}"
        stem="${base%.*}"
      fi
      ln -s "../$triple/$base" "$resdir/linux/${stem}-${arch}.${ext}"
    done
  done
}

package_compiler-rt-minimal-git() {
  pkgdesc="Compiler runtime libraries for clang"
  depends=('glibc' 'libgcc' 'libstdc++')

  DESTDIR="$pkgdir" ninja -C _build install-compiler-rt
  # builtins (libclang_rt.builtins.a, crtbegin/crtend.o) is its own
  # bootstrap-order CMake external-project step, separate from
  # install-compiler-rt; needed for --rtlib=compiler-rt linking.
  DESTDIR="$pkgdir" ninja -C _build install-builtins
  install -d "$pkgdir"/$_install_location/lib/clang/${pkgver%%.*}/include
  cp -a llvm-project/compiler-rt/include/{sanitizer,xray,fuzzer,profile} "$pkgdir"/$_install_location/lib/clang/${pkgver%%.*}/include/
  cp -a llvm-project/compiler-rt/include/orc_rt "$pkgdir"/$_install_location/lib/clang/${pkgver%%.*}/include/orc
  install -Dm755 llvm-project/compiler-rt/lib/hwasan/scripts/hwasan_symbolize "$pkgdir"/$_install_location/lib/clang/${pkgver%%.*}/bin/hwasan_symbolize
  install -Dm644 llvm-project/compiler-rt/LICENSE.TXT "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  install -d "$pkgdir"/$_install_location/lib/clang/${pkgver%%.*}/share
  cat llvm-project/compiler-rt/lib/dfsan/done_abilist.txt llvm-project/compiler-rt/lib/dfsan/libc_ubuntu1404_abilist.txt \
    > "$pkgdir"/$_install_location/lib/clang/${pkgver%%.*}/share/dfsan_abilist.txt

  local syms triple
  while read -r syms; do
    triple=$(basename "$(dirname "$syms")")
    install -Dm644 "$syms" "$pkgdir"/$_install_location/lib/clang/${pkgver%%.*}/lib/$triple/$(basename "$syms")
  done < <(find _build -path '*lib/*-pc-linux-gnu/*' \( -name '*.a.syms' -o -name '*.so.syms' \))

  _compat_old_resource_dir_symlinks
}

# vim:set ts=2 sw=2 et:
