# Maintainer: Javier Tia <floss@jetm.me>

# EXPERIMENTAL source build of tgk with its bundled Ladybird runtime.
#
# tgk renders web pages, charts and non-PNG images through tgk-ladybird-host, a
# helper linked against one pinned Ladybird commit (hosts/ladybird/LADYBIRD_REVISION),
# so the runtime has to be built from that exact revision. This runs upstream's
# own xtask steps natively instead of through its Ubuntu container:
#
#   cargo xtask ladybird   builds the pinned Ladybird; Meta/ladybird.py clones
#                          vcpkg and builds Ladybird's dependencies, so the build
#                          needs network access, like the AUR ladybird package
#   cargo xtask runtime    assembles, verifies and packs the runtime
#
# The whole build needs network access (vcpkg ports, rustup toolchains and cargo
# crates), so it cannot run in a network-restricted chroot. On a 32-core host it
# took 13 minutes and a 30 GB build directory. tgk-bin installs upstream's
# prebuilt tarball and needs none of this.
pkgname=tgk
pkgver=0.2.0
pkgrel=1
# hosts/ladybird/LADYBIRD_REVISION at v${pkgver}
_ladybird=20fa4e74ebbca7b0db7c9ecd9ccc37f28756c649
pkgdesc='Render images, web pages and charts inline in the terminal'
arch=('x86_64')
url='https://github.com/terminal-graphics/tgk'
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++' 'libatomic' 'libdrm' 'libpipewire'
         'libpulse' 'vulkan-icd-loader' 'ca-certificates' 'fontconfig'
         'ttf-liberation')
makedepends=('autoconf' 'autoconf-archive' 'automake' 'clang' 'cmake'
             'compiler-rt' 'curl' 'file' 'git' 'glslang' 'libdrm' 'libglvnd'
             'libpipewire' 'libpulse' 'libtool' 'libxcb' 'lld' 'llvm' 'make'
             'nasm' 'ncurses' 'ninja' 'patch' 'pkgconf' 'python' 'qt6-base'
             'qt6-positioning' 'qt6-tools' 'rustup' 'tar' 'unzip'
             'vulkan-headers' 'wayland' 'xcb-util-wm' 'xz' 'zip')
conflicts=('tgk-bin' 'topgit')
# The runtime is built by upstream's xtask with its own flags, and Linux needs no stripping.
options=('!lto' '!debug' '!strip' '!buildflags' '!staticlibs' '!emptydirs')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
        "ladybird::git+https://github.com/LadybirdBrowser/ladybird.git#commit=${_ladybird}")
sha256sums=('ce67615262c0e30bfd096fdbf5ec19c49c9e3bb19130b9b2a6caa064b11fc4bf'
            'SKIP')

prepare() {
  # xtask insists on a clean clone of the pinned commit in its own cache
  # directory, so hand it the one makepkg already fetched.
  export XDG_CACHE_HOME="${srcdir}/cache"
  local _clone="${XDG_CACHE_HOME}/tgk/ladybird"
  mkdir -p "${_clone%/*}"
  git clone -q "${srcdir}/ladybird" "${_clone}"
  git -C "${_clone}" -c advice.detachedHead=false checkout -q --detach "${_ladybird}"

  # Both pins are installed up front, as upstream's Dockerfile does for tgk's:
  # cargo races on installing a toolchain, and rustup 1.28 and later do not
  # install a missing one on first use.
  (cd "${srcdir}/${pkgname}-${pkgver}" && rustup toolchain install)
  (cd "${_clone}" && rustup toolchain install)

  cd "${srcdir}/${pkgname}-${pkgver}"
  cargo fetch --locked
}

build() {
  export XDG_CACHE_HOME="${srcdir}/cache"
  export CC=clang CXX=clang++
  # Use the system cmake and ninja rather than vcpkg downloading its own.
  export VCPKG_FORCE_SYSTEM_BINARIES=1 VCPKG_DISABLE_METRICS=1
  unset CARGO_TARGET_DIR

  cd "${srcdir}/${pkgname}-${pkgver}"
  cargo xtask ladybird
  cargo xtask runtime
  cargo build --release --frozen --package tg
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  install -Dm755 target/release/tg "${pkgdir}/usr/bin/tg"

  # tg finds the runtime at ../libexec/tgk/runtime relative to its own path.
  local _unpacked="${srcdir}/runtime-unpacked"
  mkdir -p "${_unpacked}"
  bsdtar -xf target/runtime/tgk-ladybird-runtime-*-linux-x86_64.tar.gz -C "${_unpacked}"
  install -dm755 "${pkgdir}/usr/libexec/tgk"
  mv "${_unpacked}"/tgk-ladybird-runtime-*-linux-x86_64 "${pkgdir}/usr/libexec/tgk/runtime"

  # Generated the way xtask package does: in a scrubbed environment.
  local _pair _shell _path
  for _pair in zsh:share/zsh/site-functions/_tg \
               bash:share/bash-completion/completions/tg \
               fish:share/fish/vendor_completions.d/tg.fish; do
    _shell=${_pair%%:*}
    _path=${_pair#*:}
    install -dm755 "${pkgdir}/usr/${_path%/*}"
    env -i HOME="${srcdir}" PATH=/usr/bin:/bin \
      "${PWD}/target/release/tg" "--bpaf-complete-style-${_shell}" \
      > "${pkgdir}/usr/${_path}"
  done

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# vim:set ts=2 sw=2 et:
