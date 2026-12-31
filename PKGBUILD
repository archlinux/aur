# Maintainer: vii <coderdayton14 at gmail dot com>

pkgname=nightcap
pkgver=0.7.4
pkgrel=1
pkgdesc='Android x86-64 Roblox compatibility runtime for Linux'
arch=('x86_64')
url='https://github.com/CoderDayton/nightcap'
license=('Apache-2.0')
depends=(
  'capstone'
  'curl'
  'ffmpeg'
  'fontconfig'
  'glib2'
  'glibc'
  'gtk4'
  'hicolor-icon-theme'
  'libadwaita'
  'libelf'
  'libgcc'
  'libglvnd'
  'libplacebo'
  'libpng'
  'libsecret'
  'libsoup3'
  'libstdc++'
  'libutf8proc'
  'libyaml'
  'minizip'
  'openssl'
  'openxr'
  'sdl3>=3.4'
  'sdl3_ttf'
  'vulkan-icd-loader'
  'webkitgtk-6.0'
  'zlib'
)
makedepends=(
  'cmake>=3.20'
  'git'
  'lld'
  'ninja'
  'nlohmann-json'
  'pkgconf'
  'vulkan-headers'
)
optdepends=('gamemode: Feral GameMode integration')
provides=('mocktail')
conflicts=('mocktail' 'nightcap-bin' 'nightcap-git')
options=('!debug' '!lto')
_smaa_commit=71c806a838bdd7d517df19192a20f0c61b3ca29d
_smaa_url="https://raw.githubusercontent.com/iryoku/smaa/${_smaa_commit}"
source=(
  "nightcap::git+https://github.com/CoderDayton/nightcap.git#tag=v${pkgver}"
  "smaa-AreaTex-${_smaa_commit}.h::${_smaa_url}/Textures/AreaTex.h"
  "smaa-SearchTex-${_smaa_commit}.h::${_smaa_url}/Textures/SearchTex.h"
  "smaa-LICENSE-${_smaa_commit}.txt::${_smaa_url}/LICENSE.txt"
)
sha256sums=(
  'SKIP'
  '1933bf43ce86ba71f7ed5f0fa94b148610c634dc3395b9bc67a817d51ee73af2'
  '1fac315ab5f87b60083c9b8387af17f056204d3d1bf21500f2acc5b3e8c1a37a'
  '2b848b67ba50ac40b53e11cf1ccdaee2a190ca83b4652cba695a5f1ce81f52ae'
)

prepare() {
  cd nightcap

  sed -i \
    's|add_subdirectory(third_party/Vulkan-Headers EXCLUDE_FROM_ALL)|find_package(VulkanHeaders CONFIG REQUIRED)|' \
    CMakeLists.txt

  # The VR renderer needs only SMAA's lookup textures and licence.
  install -Dm644 "../smaa-AreaTex-${_smaa_commit}.h" third_party/smaa/Textures/AreaTex.h
  install -Dm644 "../smaa-SearchTex-${_smaa_commit}.h" third_party/smaa/Textures/SearchTex.h
  install -Dm644 "../smaa-LICENSE-${_smaa_commit}.txt" third_party/smaa/LICENSE.txt
}

build() {
  cmake -S nightcap -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DMOCKTAIL_DEFAULT_COMPATIBILITY_MANIFEST=/usr/share/mocktail/metadata/roblox_compatibility.json \
    -DMOCKTAIL_DEFAULT_SIGNING_TRUST_MANIFEST=/usr/share/mocktail/metadata/roblox_signing_certificates.json \
    -DMOCKTAIL_ENABLE_UPSTREAM_JNIVM=OFF \
    -DMOCKTAIL_ENABLE_VR=ON \
    -DMOCKTAIL_USE_SYSTEM_OPENXR=ON \
    -DBUILD_TESTING=OFF
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
  install -Dm644 nightcap/LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
