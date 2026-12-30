# Maintainer: CoderDayton <coderdayton14@gmail.com>

pkgname=nightcap-mac-git
pkgver=0.3.3.r0.g5a129bd7
pkgrel=1
pkgdesc="Runs Roblox's macOS client on Linux (latest main)"
arch=('x86_64')
url='https://github.com/CoderDayton/nightcap-mac'
license=('GPL-3.0-or-later')
depends=(
  'cairo'
  'curl'
  'ffmpeg'
  'fontconfig'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'graphene'
  'gtk4'
  'harfbuzz'
  'hicolor-icon-theme'
  'kirigami'
  'kwindowsystem'
  'libelf'
  'libgcc'
  'libpng'
  'libsecret'
  'libsoup3'
  'libstdc++'
  'libyaml'
  'llvm-libs>=22'
  'minizip'
  'openssl'
  'pango'
  'qt6-declarative'
  'qt6-svg'
  'sdl3>=3.4'
  'sdl3_ttf'
  'vulkan-icd-loader'
  'webkitgtk-6.0'
  'zlib'
)
makedepends=(
  'clang>=22'
  'cmake>=3.24'
  'git'
  'lld>=22'
  'llvm>=22'
  'ninja'
  'nlohmann-json'
  'openxr'
  'pkgconf'
  'python'
  'qt6-shadertools'
  'spirv-headers'
  'vulkan-headers'
)
optdepends=('gamemode: Feral GameMode integration'
            'openxr: VR in OpenXR headsets')
provides=('nightcap-mac')
conflicts=('nightcap-mac' 'nightcap-mac-bin')
options=('!debug' '!lto' 'strip')

_llvm=23.1.4
_vma=3.5.0
_apple=(
  'xnu-12377.121.6'
  'Libc-1752.120.2'
  'libpthread-539.100.4'
  'Libinfo-600'
  'dyld-1378'
  'libplatform-375.120.2'
  'libmalloc-812.100.31'
)
source=(
  'nightcap-mac::git+https://github.com/CoderDayton/nightcap-mac.git'
  'Vulkan-Headers::git+https://github.com/KhronosGroup/Vulkan-Headers.git'
  "https://github.com/llvm/llvm-project/releases/download/llvmorg-${_llvm}/llvm-project-${_llvm}.src.tar.xz"
  "VulkanMemoryAllocator-${_vma}.tar.gz::https://github.com/GPUOpen-LibrariesAndSDKs/VulkanMemoryAllocator/archive/refs/tags/v${_vma}.tar.gz"
)
for _tag in "${_apple[@]}"; do
  source+=("${_tag}.tar.gz::https://github.com/apple-oss-distributions/${_tag%-*}/archive/refs/tags/${_tag}.tar.gz")
done
sha256sums=(
  'SKIP'
  'SKIP'
  '819ecf7351f1a66f76b2d701d8942faaf5faeb324cb90c9d5b090de142434bb2'
  'c5f3db848fca9cb9726b41f256cc3007773321fa92a86d1e0902e66474e8a9e3'
  '3898466e5f4ba16c6e2ea291987e097792349a0b34dda89191c4b5e8da29118c'
  'b7b6c6d185ef59187c392824ef464a0ebdb6b962d1574abbb93d3aa15e20d826'
  'c815492b81044b1cf8d53b124a9ac9503697439e96325daac982adad934d7cd4'
  'ea37be1f7876e8ca20761ab03f484f1cb0fa1ac15c437bb5615167c88529563b'
  '509c8b081153a7b9ff08d6ddf0a681c0ab5190e1e336ef2e9748b801bdb9c59e'
  'c0962595da8899cf54445698fd71bddc2118edb8ce8e3d6e11a29ef96ad754bc'
  'a2966b7790c9dc7b66af22160070b9f7faa9aceb8eb1f89b36cbeb82811d5fff'
)

pkgver() {
  cd "${srcdir}/nightcap-mac"
  if git describe --long --tags >/dev/null 2>&1; then
    git describe --long --tags | sed 's/^v//; s/-\([0-9]*\)-g/.r\1.g/'
  else
    printf '%s.r%s.g%s' \
      "$(awk '/^[[:space:]]*VERSION[[:space:]]+[0-9]/ { print $2; exit }' CMakeLists.txt)" \
      "$(git rev-list --count HEAD)" \
      "$(git rev-parse --short HEAD)"
  fi
}

prepare() {
  cd "${srcdir}/nightcap-mac"
  git submodule init third_party/Vulkan-Headers
  git config submodule.third_party/Vulkan-Headers.url "${srcdir}/Vulkan-Headers"
  git -c protocol.file.allow=always submodule update third_party/Vulkan-Headers
  cd "${srcdir}"
  mkdir -p apple-oss
  for _tag in "${_apple[@]}"; do
    ln -sfn "../${_tag%-*}-${_tag}" "apple-oss/${_tag}"
  done
}

build() {
  NIGHTCAP_APPLE_OSS="${srcdir}/apple-oss" \
  cmake -S "${srcdir}/nightcap-mac" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DBUILD_TESTING=OFF \
    -DNIGHTCAP_SDL=ON \
    -DNIGHTCAP_CURL=ON \
    -DNIGHTCAP_UI=ON \
    -DNIGHTCAP_WEBVIEW=ON \
    -DNIGHTCAP_LLVM_SOURCE_DIR="${srcdir}/llvm-project-${_llvm}.src" \
    -DNIGHTCAP_VMA_SOURCE_DIR="${srcdir}/VulkanMemoryAllocator-${_vma}"
  NIGHTCAP_APPLE_OSS="${srcdir}/apple-oss" cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
  install -Dm644 "${srcdir}/nightcap-mac/LICENSE" \
    "${pkgdir}/usr/share/licenses/nightcap-mac/LICENSE"
}
