# shellcheck shell=bash disable=SC2034,SC2154
# makepkg reads the package variables and sets srcdir and pkgdir.

# Maintainer: Sergiu Deitsch <sergiu dot deitsch at gmail dot com>
pkgname=mull
pkgver=0.39.1
pkgrel=1
pkgdesc="Practical mutation testing and fault injection for C and C++"
arch=(x86_64)
url="https://mull-project.com"
license=(Apache-2.0)
depends=(clang clang-libs glibc libgcc libLLVM.so)
makedepends=(bazel git llvm)
# The binaries carry no debug symbols, so the debug package would be empty.
options=(!debug)
source=("$pkgname-$pkgver.tar.gz::https://github.com/mull-project/mull/archive/refs/tags/$pkgver.tar.gz"
        arch-linux-support.patch
        valid_age.c)
sha256sums=('8648f387fa21299463c2787393640f27ba199ff9728715b36757d182696711d9'
            'c8374d6dfc3de8467b228d93d47c5826cb1297b60d404ca7f9ac1ded99177957'
            'd96b721f8a1cb83721163ca88e8da592c9d6f5a837cd971218e3fb7c6405b470')

# The Clang plugin works only with the LLVM release it was compiled against,
# so the build targets the LLVM of the build environment.
# The package therefore blocks upgrades to the next LLVM major version: remove
# it, upgrade, and rebuild it once Mull supports that version.
_llvm_major() {
  local version
  version=$(llvm-config --version)
  printf '%s\n' "${version%%.*}"
}

# Pins clang-libs to the LLVM release of the build. makepkg generates .SRCINFO
# from the assignments in package() without running them, so the pins that
# need the version are made here rather than there.
_pin_clang_libs() {
  local llvm_major
  llvm_major=$(_llvm_major)
  depends=("${depends[@]/#clang-libs/"clang-libs>=$llvm_major"}" "clang-libs<$((llvm_major + 1))")
}

_bazel() {
  bazel --output_user_root="$srcdir/bazel" --max_idle_secs=60 "$@"
}

prepare() {
  cd "$pkgname-$pkgver" || return
  # Build with the Bazel of the distribution rather than the exact release
  # pinned upstream, which the Bazel wrapper would otherwise insist on.
  rm .bazelversion
  patch -Np1 -i "$srcdir/arch-linux-support.patch"
}

# Bazel downloads toolchains and Rust crates, which needs network access and
# several GB of disk space.
build() {
  cd "$pkgname-$pkgver" || return
  local llvm_major
  llvm_major=$(_llvm_major)
  # Writable outputs let makepkg remove the build tree afterwards.
  _bazel build \
    --compilation_mode=opt \
    --experimental_writable_outputs \
    --stamp \
    //rust/mull-tools:mull-runner \
    //rust/mull-tools:mull-reporter \
    //rust/mull-docs:generate-docs \
    "//:mull-ir-frontend-$llvm_major-gen" \
    "//:mull-instrument-$llvm_major" \
    "//:mull-rewriter-$llvm_major"
}

check() {
  local bin="$srcdir/$pkgname-$pkgver/bazel-bin"
  local llvm_major
  llvm_major=$(_llvm_major)
  cd "$srcdir" || return
  # The program tests valid_age with 20 and 25 but not with the boundary 21,
  # so of the four mutants exactly the one that turns >= into > survives.
  clang -fpass-plugin="$bin/mull-ir-frontend-$llvm_major" \
    -g -grecord-command-line valid_age.c -o valid_age
  "$bin/rust/mull-tools/mull-runner" --no-cache --allow-surviving \
    ./valid_age >mull-runner.log
  cat mull-runner.log
  grep -qF 'Survived: Replaced >= with > [cxx_ge_to_gt]' mull-runner.log
  grep -qF 'Mutation score: 75%' mull-runner.log
}

package() {
  local llvm_major
  llvm_major=$(_llvm_major)
  _pin_clang_libs

  cd "$pkgname-$pkgver/bazel-bin" || return
  install -Dm755 -t "$pkgdir/usr/bin" \
    rust/mull-tools/mull-runner \
    rust/mull-tools/mull-reporter \
    "mull-instrument-$llvm_major" \
    "mull-rewriter-$llvm_major"
  install -Dm755 -t "$pkgdir/usr/lib" "mull-ir-frontend-$llvm_major"

  cd rust/mull-docs || return
  local tool
  for tool in mull-runner mull-reporter; do
    install -Dm644 -t "$pkgdir/usr/share/man/man1" "$tool.1"
    install -Dm644 "$tool.bash" "$pkgdir/usr/share/bash-completion/completions/$tool"
    install -Dm644 "$tool.zsh" "$pkgdir/usr/share/zsh/site-functions/_$tool"
    install -Dm644 -t "$pkgdir/usr/share/fish/vendor_completions.d" "$tool.fish"
  done
}
