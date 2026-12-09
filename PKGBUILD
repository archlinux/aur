# Maintainer:
# Contributor: ahmetlii

_pkgname="organicmaps"
pkgname="$_pkgname-git"
pkgver=2026.12.02.r9.g2d9b7e3
pkgrel=1
pkgdesc="An offline maps app for travelers, tourists, hikers, and cyclists, using crowd-sourced OpenStreetMap data"
url="https://github.com/organicmaps/organicmaps"
license=("Apache-2.0")
arch=("x86_64" "aarch64" "riscv64")

depends=(
  'hicolor-icon-theme'
  'libglvnd'
  'python'
  'qt6-base'
  'qt6-positioning'
  'qt6-svg'
)
makedepends=(
  'cmake'
  'git'
  'glm'
  'libxcursor'
  'libxi'
  'libxinerama'
  'libxrandr'
  'ninja'
  'qt6-tools'
  'vulkan-headers'
  'vulkan-tools'
)

provides=("$_pkgname")
conflicts=("$_pkgname")

options=('!lto')

_pkgsrc="$_pkgname"
#source=("$_pkgsrc"::"git+$url.git")
#sha256sums=('SKIP')

prepare() {
  # partial clone because repo is 8GB
  if [ ! -e "$_pkgsrc" ]; then
    git clone --filter=tree:0 "$url.git" "$_pkgsrc"
    cd "$_pkgsrc"
  else
    cd "$_pkgsrc"
    git reset --hard
    git clean -f -d -x
    git pull
  fi

  git rm -r '3party/CMake-MetalShaderSupport'
  git rm -r '3party/Vulkan-Headers'
  git rm -r '3party/glm'

  git submodule update --init --recursive --depth 1

  # warn instead of error
  sed -e 's&FATAL_ERROR&WARNING&g' -i CMakeLists.txt

  # skip custom linker options
  sed -e 's&PLATFORM_LINUX OR PLATFORM_ANDROID&FALSE&' -i CMakeLists.txt

  # skip custom compiler options
  sed -e '1i macro(add_compile_options)\nmessage(STATUS "PKGBUILD: ignoring add_compile_options(${ARGV})")\nendmacro()' -i CMakeLists.txt
}

pkgver() {
  cd "$_pkgsrc"
  local _tag _version _revision _hash
  _tag=$(git tag -l '[0-9]*' | sort -rV | head -1)
  _version=$(sed -E 's&-.*$&&' <<< "${_tag:?}")
  _revision=$(git rev-list --count --cherry-pick "$_tag"..HEAD)
  _commit=$(git rev-parse --short=7 HEAD)
  printf '%s.r%s.g%s' "${_version:?}" "${_revision:?}" "${_commit:?}"
}

build() {
  CFLAGS+=" -DNDEBUG"
  CXXFLAGS+=" -DNDEBUG"

  local _cmake_options=(
    -B build
    -S "$_pkgsrc"
    -G Ninja
    -DCMAKE_BUILD_TYPE=None
    -DCMAKE_INSTALL_PREFIX='/usr'
    -DCMAKE_UNITY_BUILD=OFF
    -Wno-author
  )

  cmake "${_cmake_options[@]}"
  cmake --build build
}

check() {
  ctest --test-dir build --verbose --timeout 300 || :
}

package() {
  DESTDIR="$pkgdir" cmake --install build

  rm -rf "$pkgdir"/usr/include
  rm -rf "$pkgdir"/usr/lib
  rm -rf "$pkgdir"/usr/share/organicmaps/data/*test*
}
