# Maintainer: Sefa Eyeoglu <contact@scrumplex.net>
# Maintainer: txtsd <aur.archlinux@ihavea.quest>
# Maintainer: seth <getchoo at tuta dot io>
# Contributor: Elijah Gregg <lovetocode999 at tilde dot team>
# Contributor: Lenny McLennington <lennymclennington@protonmail.com>
# Contributor: Miko <mikoxyzzz@gmail.com>
# Contributor: Cheru Berhanu <aur attt cheru doot dev>

pkgname=prismlauncher-git
_pkgname=${pkgname%-git}
pkgver=12.0.0.pre1.r230.g40dc36e34
pkgrel=1
pkgdesc='Minecraft launcher with ability to manage multiple instances'
arch=(i686 x86_64 aarch64)
url='https://prismlauncher.org'
license=('GPL-3.0-only AND LGPL-3.0-or-later AND LGPL-2.0-or-later AND Apache-2.0 AND MIT AND LicenseRef-Batch AND OFL-1.1')
depends=(
  hicolor-icon-theme
  java-runtime=17
  libgl
  qt6-imageformats
  qt6-svg
  qt6-wayland
  cmark           # libcmark.so.0.31.2
  glibc           # libc.so.6, libm.so.6
  libarchive      # libarchive.so.13
  libgcc          # libgcc_s.so.1
  libstdc++       # libstdc++.so.6
  qrencode        # libqrencode.so.4
  qt6-base        # libQt6Core.so.6, libQt6Gui.so.6, libQt6Widgets.so.6, libQt6DBus.so.6, libQt6Network.so.6, libQt6OpenGL.so.6, libQt6Xml.so.6
  qt6-networkauth # libQt6NetworkAuth.so.6
  tomlplusplus    # libtomlplusplus.so.3
  zlib            # libz.so.1
)
provides=('prismlauncher')
conflicts=('prismlauncher')
makedepends=(
  cmake
  extra-cmake-modules
  gamemode
  git
  jdk17-openjdk
  scdoc
  strip-nondeterminism
  vulkan-headers
)
optdepends=(
  'glfw: to use system GLFW libraries'
  'openal: to use system OpenAL libraries'
  'sdl3: to use system SDL libraries'
  'visualvm: Profiling support'
  'xorg-xrandr: for older minecraft versions'
  'java-runtime=8: for older minecraft versions'
  'orca: minecraft screen reader'
  'flite: minecraft voice narration'
  'gamemode: to optimize gameplay'
)
source=(
  'git+https://github.com/PrismLauncher/PrismLauncher.git'
  'git+https://github.com/PrismLauncher/libnbtplusplus.git'
  {lionshead,batch,mdi}.license
)
sha256sums=('SKIP'
            'SKIP'
            '2ee3ba8d96e9882150783b6444651ea4a65d779532ecac8646f2ecd3a48c2770'
            '009e25d32aab6dbae193aac4b82fa1a26cb07f288225b2906da425a0f219bc4c'
            '32646946afc31ef5a4ce2cbb5a5a68a9f552c540a78ef23344c51c3efca58fa6')

pkgver() {
  cd "PrismLauncher"

  git describe --long --tags | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "PrismLauncher"

  # on makepkg's branch the About dialog reports "makepkg" as release channel
  git checkout -q --detach

  git submodule init
  git config submodule.libraries/libnbtplusplus.url "${srcdir}/libnbtplusplus"
  git config submodule.flatpak/shared-modules.active false
  git -c protocol.file.allow=always submodule update
}

build() {
  export PATH="/usr/lib/jvm/java-17-openjdk/bin:$PATH"

  cmake -S PrismLauncher -B build \
    -DCMAKE_BUILD_TYPE='None' \
    -DCMAKE_INSTALL_PREFIX='/usr' \
    -D CMAKE_SYSTEM_VERSION= \
    -DLauncher_BUILD_PLATFORM="archlinux" \
    -DLauncher_APP_BINARY_NAME="${_pkgname}" \
    -DLauncher_QT_VERSION_MAJOR="6" \
    -DLauncher_ENABLE_JAVA_DOWNLOADER=ON \
    -DLauncher_ENABLE_GAMEMODE=ON \
    -DCMAKE_C_FLAGS="$CFLAGS -DNDEBUG" \
    -DCMAKE_CXX_FLAGS="$CXXFLAGS -DNDEBUG" \
    -Wno-author
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="${pkgdir}" cmake --install build

  # jar(1) stamps entries with the build time
  /usr/bin/vendor_perl/strip-nondeterminism -T "$SOURCE_DATE_EPOCH" "$pkgdir"/usr/share/PrismLauncher/*.jar

  # licenses
  install -Dm644 lionshead.license -t "$pkgdir"/usr/share/licenses/$pkgname/
  install -Dm644 batch.license -t "$pkgdir"/usr/share/licenses/$pkgname/
  install -Dm644 mdi.license -t "$pkgdir"/usr/share/licenses/$pkgname/
}
