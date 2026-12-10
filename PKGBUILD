# Maintainer: Evan Goode <mail@evangoo.de>
# Contributor: Giovanni Harting <anonfunc@archlinux.org>
# Contributor: Sefa Eyeoglu <contact@scrumplex.net>
# Contributor: txtsd <aur.archlinux@ihavea.quest>
# Contributor: seth <getchoo at tuta dot io>
# Contributor: fn2006 <usernamefn2006alreadyused@protonmail.com>
# Contributor: Lenny McLennington <lennymclennington@protonmail.com>
# Contributor: Elijah Gregg <lovetocode999@tilde.team>
# Contributor: Miko <mikoxyzzz@gmail.com>
# Contributor: Cheru Berhanu <aur attt cheru doot dev>
# Contributor: dada513 <dada513@protonmail.com>

pkgname=fjordlauncher
pkgver=12.0.0.0
pkgrel=1
pkgdesc="Prism Launcher fork with support for alternative auth servers"
arch=(x86_64)
url='https://github.com/unmojang/FjordLauncher'
license=('GPL-3.0-only AND LGPL-3.0-or-later AND LGPL-2.0-or-later AND Apache-2.0 AND MIT AND LicenseRef-Batch AND OFL-1.1')
depends=(
  glibc
  libarchive
  libgl
  pciutils
  qrencode
  qt6-base
  qt6-imageformats
  qt6-networkauth
  qt6-svg
  zlib
  hicolor-icon-theme
  tomlplusplus
  cmark
  libstdc++
  libgcc
)
makedepends=(
  cmake
  extra-cmake-modules
  git
  jdk17-openjdk
  ninja
  scdoc
  gamemode
  strip-nondeterminism
  vulkan-headers
)
optdepends=(
  'glfw: to use system GLFW libraries'
  'openal: to use system OpenAL libraries'
  'sdl3: to use system SDL libraries'
  'visualvm: Profiling support'
  'xorg-xrandr: for older minecraft versions'
  'orca: minecraft screen reader'
  'flite: minecraft voice narration'
  'java-runtime: use system java versions'
)
source=("git+https://github.com/unmojang/FjordLauncher.git#commit=53af63fbe15456e4952007b722b1ebf8801f06d9"
  "git+https://github.com/PrismLauncher/libnbtplusplus.git#commit=3538933614059f0f44388a2b16f3db25ce42285b"
  {lionshead,batch,mdi}.license)
b2sums=('SKIP'
        'SKIP'
        'be4289832af95b1cd6e721dc16b84a034533de9718d9b43a49bd08dd6fe4e28eaa15228bfb311867b18fddbda1c9fc4c91f04c6d5c1a3bcc39aaa5161425e3ba'
        '356248a6b86f06d260e0920b49d34034f79f9bc504c7fdc1849d929d2ff9b169e693a8269a2c0b34656b3802970d9b8be41a92b35177eaa3c4ccc89a702f5c9d'
        'b35c447cd9223e096a2bb75e0741a7d0a3a1606af54c957e4f276f4e6861a9b3f06ae1d646137e8d2f24ba2238c9967c76eff8cc631a68d7e48e376056982cc6')

prepare() {
  cd FjordLauncher
  # on makepkg's branch the About dialog reports "makepkg" as release channel
  git checkout -q --detach
  git submodule init libraries/libnbtplusplus
  git config submodule.libraries/libnbtplusplus.url "$srcdir"/libnbtplusplus
  git -c protocol.file.allow=always submodule update libraries/libnbtplusplus
}

build() {
  export PATH="/usr/lib/jvm/java-17-openjdk/bin/:$PATH"

  local cmake_options=(
    -B build
    -S FjordLauncher
    -G Ninja
    -D Launcher_BUILD_PLATFORM=archlinux
    -D Launcher_ENABLE_JAVA_DOWNLOADER=ON
    -D Launcher_ENABLE_GAMEMODE=ON
    -W no-dev
    -D CMAKE_BUILD_TYPE=None
    -D CMAKE_INSTALL_PREFIX=/usr
    # upstream embeds CMAKE_SYSTEM_VERSION, which defaults to the build host's uname -r
    -D CMAKE_SYSTEM_VERSION=
  )

  cmake "${cmake_options[@]}"
  cmake --build build
}

check() {
  ctest --test-dir build
}

package() {
  # licenses
  install -Dm644 lionshead.license -t "$pkgdir"/usr/share/licenses/$pkgname/
  install -Dm644 batch.license -t "$pkgdir"/usr/share/licenses/$pkgname/
  install -Dm644 mdi.license -t "$pkgdir"/usr/share/licenses/$pkgname/

  DESTDIR="$pkgdir" cmake --install build

  # Fjord Launcher: not needed since we strip out legacy fixes
  # jar(1) stamps entries with the build time
  # /usr/bin/vendor_perl/strip-nondeterminism -T "$SOURCE_DATE_EPOCH" "$pkgdir"/usr/share/PrismLauncher/*.jar
}

# vim:set ts=2 sw=2 et:
