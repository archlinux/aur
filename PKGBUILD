# shellcheck shell=bash disable=SC2016,SC2034,SC2154,SC2164

# Maintainer: William Horvath <william at horvath dot blog>

pkgname=llvm-mingw
_tag=20261215
# These must match what upstream's build scripts pin for ${_tag}. If they don't,
# prepare() fails and prints the values to put here.
_llvmver=23.1.8
_mingw_commit=6bbf64ca2c67b4571e8bd46024f6cdfe2f9c4875
_lldbmi_commit=f1fea743bf06a99b6e7f74085bd8c8db47999df5
_archs="i686 x86_64 armv7 aarch64 arm64ec"
pkgver="${_llvmver}+${_tag}"
pkgrel=2
pkgdesc="A self-contained LLVM/Clang/LLD based mingw-w64 toolchain targeting i686, x86-64, armv7, aarch64, and arm64ec"
arch=('x86_64')
url="https://github.com/mstorsjo/llvm-mingw"
license=(
  'Apache-2.0 WITH LLVM-exception' # LLVM, Clang, LLD, LLDB, libc++, libunwind, compiler-rt, OpenMP
  'ISC'                            # llvm-mingw scripts and wrappers
  'ZPL-2.1'                        # mingw-w64 headers and CRT
  'LicenseRef-MinGW-w64-runtime'   # notices mingw-w64 asks to ship with its runtime
  'MIT'                            # winpthreads, winstorecompat
  'BSD-3-Clause'                   # winpthreads, CRT profiling code
  'GPL-2.0-or-later'               # CRT profiling code (libgmon, gcrt*.o)
  'GPL-3.0-or-later'               # gendef
  'LGPL-2.1-or-later'              # widl
)
depends=(
  'glibc'
  'libedit'
  'libgcc'
  'libstdc++'
  'libxml2'
  'ncurses'
  'sh'
  'xz'
  'zlib'
  'zstd'
)
makedepends=(
  'cmake'
  'git'      # build-all.sh refuses to start without it
  'lld'      # build-llvm.sh links with lld whenever it's installed; make that consistent
  'ninja'
  'patchelf'
  'python'
)
optdepends=(
  'python: for git-clang-format, run-clang-tidy, scan-build-py, analyze-build and intercept-build'
  'python-yaml: for run-clang-tidy -export-fixes'
  'wine: for running Windows executables'
)
provides=('llvm-mingw-w64-toolchain')
# !buildflags: makepkg's CFLAGS/LDFLAGS would leak into the cross builds of the
#   Windows runtimes (CRT, libc++, compiler-rt, ...), which must not get host flags.
# !debug: upstream installs pre-stripped host binaries, so there is nothing to split off.
options=('staticlibs' '!buildflags' '!debug' '!emptydirs')
source=(
  "llvm-mingw-${_tag}.tar.gz::https://github.com/mstorsjo/llvm-mingw/archive/refs/tags/${_tag}.tar.gz"
  "https://github.com/llvm/llvm-project/releases/download/llvmorg-${_llvmver}/llvm-project-${_llvmver}.src.tar.xz"{,.sig}
  "mingw-w64-${_mingw_commit}.tar.gz::https://github.com/mingw-w64/mingw-w64/archive/${_mingw_commit}.tar.gz"
  "lldb-mi-${_lldbmi_commit}.tar.gz::https://github.com/lldb-tools/lldb-mi/archive/${_lldbmi_commit}.tar.gz"
)
sha256sums=('cbdca5d38ce3538351244668ede36b9000f3a09b8b38c51a17840c813db4dd1c'
            '3c29e3e3f31b01df916fabbbf3590bb1901e6e88f96daa1891f9722a33916433'
            'SKIP'
            '923b77197fc91a1e16eac5130d64fb205af626bc55e469b0038cfca4b7662e04'
            '6955173afb407d1e92db99292f2c740018b3731a05540698d6aa5884313ce684')
validpgpkeys=(
  'D574BD5D1D0E98895E3BF90044F2485E45D59042' # Tobias Hieta
  '474E22316ABF4785A88C6E8EA2C794A986419D8A' # Tom Stellard
)

# Settings shared by build() and check().
_buildenv() {
  # The Windows targets' configure scripts run their test programs, which
  # starts Wine on hosts that registered it with binfmt_misc. Keep Wine
  # headless, without Mono/Gecko install prompts, and out of the builder's
  # home directory.
  export DISPLAY='' WAYLAND_DISPLAY=''
  export WINEPREFIX="${srcdir}/wineprefix" WINEDLLOVERRIDES='mscoree,mshtml=' WINEDEBUG=-all

  export TOOLCHAIN_ARCHS="${_archs}"
}

prepare() {
  cd "llvm-mingw-${_tag}"

  # Check the pins at the top against what upstream's scripts expect.
  local up_llvm up_mingw up_lldbmi up_archs
  up_llvm=$(sed -n 's/^: ${LLVM_VERSION:=llvmorg-\(.*\)}$/\1/p' build-llvm.sh)
  up_mingw=$(sed -n 's/^: ${MINGW_W64_VERSION:=\(.*\)}$/\1/p' build-mingw-w64.sh)
  up_lldbmi=$(sed -n 's/^: ${LLDB_MI_VERSION:=\(.*\)}$/\1/p' build-lldb-mi.sh)
  up_archs=$(sed -n 's/^: ${ARCHS:=${TOOLCHAIN_ARCHS-\(.*\)}}$/\1/p' build-mingw-w64.sh)
  if [[ $up_llvm != "$_llvmver" || $up_mingw != "$_mingw_commit" ||
        $up_lldbmi != "$_lldbmi_commit" || $up_archs != "$_archs" ]]; then
    printf 'Pinned versions do not match llvm-mingw %s. It expects:\n' "${_tag}" >&2
    printf '  _llvmver=%s\n  _mingw_commit=%s\n  _lldbmi_commit=%s\n  _archs="%s"\n' \
      "$up_llvm" "$up_mingw" "$up_lldbmi" "$up_archs" >&2
    return 1
  fi

  # Point the build scripts at the sources fetched above, so they don't clone
  # anything themselves. -n replaces an existing link instead of descending into it.
  ln -sfn "../llvm-project-${_llvmver}.src" llvm-project
  ln -sfn "../mingw-w64-${_mingw_commit}" mingw-w64
  ln -sfn "../lldb-mi-${_lldbmi_commit}" lldb-mi
}

build() {
  cd "llvm-mingw-${_tag}"
  _buildenv

  # Same flags as upstream's release builds, plus:
  # - no Lua scripting in LLDB (enabled automatically whenever Lua and SWIG
  #   happen to be installed);
  # - no VCS info in version strings: the release tarball has no .git, so LLVM
  #   would pick up the enclosing AUR checkout's remote and commit instead.
  export LLVM_CMAKEFLAGS="-DLLVM_ENABLE_LIBXML2=OFF -DLLDB_ENABLE_PYTHON=OFF -DLLDB_ENABLE_LUA=OFF -DLLVM_APPEND_VC_REV=OFF"

  # Start from an empty prefix, so nothing from an earlier build gets packaged.
  rm -rf "${srcdir}/install"
  ./build-all.sh "${srcdir}/install/llvm-mingw"
}

check() {
  cd "llvm-mingw-${_tag}"
  _buildenv

  # Compile upstream's tests for every target. RUN_X86_64=false stops
  # run-tests.sh from running them under Wine, which depends on the host's Wine.
  RUN_X86_64=false ./run-tests.sh "${srcdir}/install/llvm-mingw"
  ./test-libcxx-module.sh "${srcdir}/install/llvm-mingw"
}

package() {
  install -d "${pkgdir}/opt"
  # --no-preserve=ownership: under fakeroot, cp -a alone would record the build user as owner.
  cp -a --no-preserve=ownership "${srcdir}/install/llvm-mingw" "${pkgdir}/opt/"

  # Upstream's lldb-mi keeps a RUNPATH into the build tree, so it would pick up
  # the system's liblldb (or a planted one) instead of the one shipped here.
  patchelf --set-rpath '$ORIGIN/../lib' "${pkgdir}/opt/${pkgname}/bin/lldb-mi"

  install -Dm644 /dev/stdin "${pkgdir}/etc/profile.d/${pkgname}.sh" <<'EOF'
export PATH="${PATH}:/opt/llvm-mingw/bin"
EOF

  local _lic="${pkgdir}/usr/share/licenses/${pkgname}"
  cd "${srcdir}/llvm-mingw-${_tag}"
  install -Dm644 LICENSE.txt "${_lic}/LICENSE.llvm-mingw.txt"
  install -Dm644 llvm-project/LICENSE.TXT "${_lic}/LICENSE.llvm.txt"
  cd mingw-w64
  install -Dm644 COPYING "${_lic}/COPYING.MinGW-w64-meta.txt"
  install -Dm644 COPYING.MinGW-w64/COPYING.MinGW-w64.txt "${_lic}/COPYING.MinGW-w64.txt"
  install -Dm644 COPYING.MinGW-w64-runtime/COPYING.MinGW-w64-runtime.txt "${_lic}/COPYING.MinGW-w64-runtime.txt"
  install -Dm644 mingw-w64-crt/profile/COPYING "${_lic}/COPYING.profile.txt"
  install -Dm644 mingw-w64-crt/profile/CYGWIN_LICENSE "${_lic}/CYGWIN_LICENSE.profile.txt"
  install -Dm644 mingw-w64-libraries/winpthreads/COPYING "${_lic}/COPYING.winpthreads.txt"
  install -Dm644 mingw-w64-libraries/winstorecompat/COPYING "${_lic}/COPYING.winstorecompat.txt"
  install -Dm644 mingw-w64-tools/gendef/COPYING "${_lic}/COPYING.gendef.txt"

  # Upstream also copies license files into the prefix; they're installed above.
  find "${pkgdir}/opt/${pkgname}" -type f \
    \( -name '*COPYING*' -o -name '*LICENSE*' -o -name '*.exe.manifest' -o -name '*.la' \) -delete
}
