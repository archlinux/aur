# Maintainer: Your Name <you at example dot com>

pkgname=openposeidon-git
_pkgname=openposeidon
pkgver=0.2.r13.gcde1bba
pkgrel=1
pkgdesc="Open Poseidon Engine: open-source Arma: Cold War Assault engine with a Vulkan (wgpu) renderer (game data not included)"
arch=('x86_64')
url="https://github.com/koosoli/OpenPoseidon"
license=('GPL-3.0-or-later')
depends=(
  'gcc-libs'
  'glibc'
  'libglvnd'
  'systemd-libs'
  'vulkan-icd-loader'
)
makedepends=(
  'autoconf-archive'
  'clang'
  'cmake'
  'git'
  'gettext'
  'libtool'
  'ninja'
  'pkgconf'
  'python'
  'rust'
  'vcpkg'
)
optdepends=('vulkan-driver: wgpu (Vulkan) renderer')
provides=("$_pkgname")
conflicts=("$_pkgname")
install="$_pkgname.install"
# The upstream build stages already-stripped binaries; makepkg's GCC-style LTO
# flags are not meant for this clang + cargo build.
options=('!lto' '!debug')
source=("$_pkgname::git+https://github.com/koosoli/OpenPoseidon.git")
sha256sums=('SKIP')

_preset=linux-x64-clang-rel
_dist=x64-linux-rel

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  # The vcpkg package ships only the tool. Fetch its standalone bundle (CMake
  # toolchain and scripts); ports then resolve from vcpkg.json's builtin-baseline
  # through the git registry. The bundle config is read from the executable's
  # own directory, so the binary has to sit inside VCPKG_ROOT (a symlink doesn't).
  export VCPKG_ROOT="$srcdir/vcpkg-root"
  export VCPKG_DISABLE_METRICS=1
  vcpkg bootstrap-standalone
  install -m755 /usr/bin/vcpkg "$VCPKG_ROOT/vcpkg"

  cd "$_pkgname"
  export CARGO_HOME="$srcdir/cargo-home"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_pkgname"

  export VCPKG_ROOT="$srcdir/vcpkg-root"
  export VCPKG_DISABLE_METRICS=1
  export CARGO_HOME="$srcdir/cargo-home"
  # The legacy engine sources are not clean under makepkg's -Werror=format-security.
  CFLAGS=${CFLAGS/-Werror=format-security/}
  CXXFLAGS=${CXXFLAGS/-Werror=format-security/}

  # Configuring runs `vcpkg install` for the manifest dependencies (network access).
  cmake --preset "$_preset" \
    -DCMAKE_C_COMPILER_LAUNCHER= \
    -DCMAKE_CXX_COMPILER_LAUNCHER=
  cmake --build "build/$_preset" --target PoseidonGame PoseidonServer PoseidonTools
}

package() {
  cd "$_pkgname"

  install -d "$pkgdir/opt/$_pkgname"
  cp -a --no-preserve=ownership "dist/$_dist/." "$pkgdir/opt/$_pkgname/"
  find "$pkgdir/opt/$_pkgname" -name '*.debug' -delete

  install -d "$pkgdir/usr/bin"
  local _bin
  for _bin in OpenPoseidon PoseidonServer PoseidonTools; do
    ln -s "/opt/$_pkgname/$_bin" "$pkgdir/usr/bin/$_bin"
  done

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 THIRD_PARTY_NOTICES.md "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_NOTICES.md"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
