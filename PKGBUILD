# Maintainer: jenrant <jera_aur@protonmail.com>

_pkgname=rpcs3-libretro
pkgname=libretro-rpcs3-git
pkgver=0.0.44.r21812.gb18b357e5
pkgrel=1
pkgdesc='PlayStation 3 emulator core for RetroArch'
arch=('x86_64' 'aarch64')
url='https://github.com/WizzardSK/rpcs3-libretro'
license=('GPL-2.0-only')
groups=('libretro')
depends=('curl' 'glibc' 'libretro-core-info' 'llvm-libs')
makedepends=('clang' 'cmake' 'git' 'glew' 'libglvnd' 'llvm' 'ninja')
provides=('libretro-rpcs3')
conflicts=('libretro-rpcs3')
source=("git+${url}.git#branch=libretro")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$_pkgname"
  local upstream_version
  upstream_version=$(
    sed -nE \
      's/.*version\{[[:space:]]*([0-9]+),[[:space:]]*([0-9]+),[[:space:]]*([0-9]+).*/\1.\2.\3/p' \
      rpcs3/rpcs3_version.cpp
  )
  [[ -n "$upstream_version" ]] || {
    error "Could not extract version from rpcs3/rpcs3_version.cpp"
    return 1
  }
  printf '%s.r%s.g%s\n' \
    "$upstream_version" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/$_pkgname"

  git remote set-url origin "$url.git"
  git submodule sync --recursive
  git submodule update --init --recursive
  
  local glew_file='3rdparty/CMakeLists.txt'
  local opengl_line='find_package(OpenGL REQUIRED OPTIONAL_COMPONENTS EGL OpenGL)'
  local opengl_replacement='find_package(OpenGL REQUIRED COMPONENTS EGL OpenGL)'
  local file

  grep -q 'set(GLEW_USE_STATIC_LIBS ON)' "$glew_file" || {
    error "Expected GLEW setting not found in $glew_file"
    return 1
  }
  sed -i 's/set(GLEW_USE_STATIC_LIBS ON)/set(GLEW_USE_STATIC_LIBS OFF)/' "$glew_file"

  for file in rpcs3/libretro/CMakeLists.txt 3rdparty/CMakeLists.txt; do
    grep -Fq "$opengl_line" "$file" || {
      error "Expected OpenGL setting not found in $file"
      return 1
    }
    sed -i "s|$opengl_line|$opengl_replacement|" "$file"
  done
}

build() {
  cd "$srcdir/$_pkgname"
  cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DUSE_NATIVE_INSTRUCTIONS=OFF \
    -DUSE_SYSTEM_CURL=ON \
    -DDISABLE_LTO=TRUE \
    -DCMAKE_FIND_PACKAGE_TARGETS_GLOBAL=ON
    
  cmake --build build --target rpcs3_libretro
}

package() {
  cd "$srcdir/$_pkgname"
  
  local core
  core=$(find build -type f -name rpcs3_libretro.so -print -quit)

  if [[ -z "$core" ]]; then
    error "Could not find rpcs3_libretro.so in build/"
    return 1
  fi

  install -Dm755 "$core" "$pkgdir/usr/lib/libretro/rpcs3_libretro.so"
}
