# Maintainer: Frederik Schwan <frederik@tty42.de>

pkgname=generals-modernized
pkgver=1.2.1
pkgrel=2
pkgdesc='Native Command & Conquer Generals and Zero Hour engine (requires original game data)'
arch=('x86_64')
url='https://github.com/Shin-Aska/Command-and-Conquer-Generals-Modernized'
license=(
  'GPL-3.0-or-later'
  'LGPL-2.1-or-later'
  'GPL-2.0-or-later'
  'Zlib'
  'BSD-3-Clause'
  'BSD-2-Clause'
  'MIT'
  'Apache-2.0'
  'Unlicense OR MIT-0'
  'CC0-1.0'
  'LicenseRef-LZH-Light'
)
depends=(
  fontconfig
  glibc
  libgcc
  libstdc++
  ttf-liberation
  vulkan-driver
  vulkan-icd-loader
)
makedepends=(
  cmake
  dbus
  git
  libdecor
  libdrm
  libx11
  libxcursor
  libxext
  libxfixes
  libxi
  libxkbcommon
  libxrandr
  libxss
  libxtst
  lld
  mesa
  ninja
  python
  systemd-libs
  unzip
  vulkan-headers
  wayland
  wayland-protocols
)
optdepends=(
  'alsa-lib: ALSA audio'
  'dbus: desktop portal integration'
  'libdecor: Wayland window decorations'
  'libpulse: PulseAudio or PipeWire audio'
  'libx11: X11 window support'
  'libxcursor: X11 cursors'
  'libxext: X11 extensions'
  'libxfixes: X11 cursor extensions'
  'libxi: X11 input'
  'libxkbcommon: keyboard support'
  'libxrandr: X11 display configuration'
  'libxss: X11 screen saver integration'
  'libxtst: X11 screen saver inhibition'
  'wayland: Wayland window support'
  'xdg-desktop-portal: game data folder chooser'
  'zenity: fallback game data folder chooser'
)
# Upstream uses LLD for circular static-library dependencies; GCC LTO is incompatible.
options=('!lto')

# Keep the dependency commits in sync with Tools/vendor.sh at the release tag.
source=(
  "$pkgname::git+$url.git#tag=v${pkgver}-classic"
  'zlib-1.1.4.zip::https://codeload.github.com/madler/zlib/zip/a383133c4e7b93113cee912f213cf9502d785fa7'
  'lzhl::git+https://github.com/TheSuperHackers/lzhl-1.0.git#commit=dfd96e2'
  'gamespy::git+https://github.com/TheSuperHackers/GamespySDK.git#commit=b1b77d8'
  'SDL3::git+https://github.com/libsdl-org/SDL.git#commit=fa2c02bb6e21974a89ea9824bc53c9932abe5f9c'
  'miniaudio::git+https://github.com/mackron/miniaudio.git#commit=9634bedb5b5a2ca38c1ee7108a9358a4e233f14d'
  'glslang::git+https://github.com/KhronosGroup/glslang.git#commit=168d452a4f460d24b588fed08477a81c44ee27a1'
  'SPIRV-Cross::git+https://github.com/KhronosGroup/SPIRV-Cross.git#commit=1a6169566c73d3da552748fc372fe2bbb856e46e'
  'SDL_shadercross::git+https://github.com/libsdl-org/SDL_shadercross.git#commit=1ff05bec573988a98ef9e0260b4da44f512b8367'
  'freetype::git+https://github.com/freetype/freetype.git#commit=0a0221a1347e2f1e07c395263540026e9a0aa7c7'
  'https://ffmpeg.org/releases/ffmpeg-8.1.2.tar.xz'
  'https://github.com/Mbed-TLS/mbedtls/releases/download/mbedtls-3.6.7/mbedtls-3.6.7.tar.bz2'
  "$pkgname.desktop"
  mission-reset.patch
)
noextract=(
  'zlib-1.1.4.zip'
  'ffmpeg-8.1.2.tar.xz'
  'mbedtls-3.6.7.tar.bz2'
)
sha256sums=('a1cc79b15c412f9f219fc9bc984712029601c7a51cb9ac83d41ccf4f1894cb5f'
            '1bdcfab5468ad13cb6a249316b7cfef7a02587162565060c64ba153135841776'
            'fbc49518e220c756540ef3d6aae85c04508ab1d37c481e787da9fe12c427a486'
            '50e466af5d2ca8933c4b247439f90c6c1f170704251545d6673358820869ec7b'
            'c0d164dcaf9f443d654cf33c9fa346dfec5bec0859782ef8913a0a131b7bca3d'
            '5c8e8abbc2a43f20324a8ae9280f4aba6ec0235923b54c99a6d1b1d999927333'
            '8643f6ebfeb91fd6cbdc1462a428862b6ea8ae288d91562603a146365d9c70c6'
            'c7b024fd9d99e49c6af671cf6c2d94e6a99c88394b818491c5071d7d75786c67'
            '4d7513eedc122742240ec125fd1619e72d593382c368049dc3f43a6c3cc4641e'
            'fbd592d50596d98cba6b27bf6028c8ed9edd473d42325e84995849c39d998836'
            '464beb5e7bf0c311e68b45ae2f04e9cc2af88851abb4082231742a74d97b524c'
            'a7e8bcbec0e6f761b4af24f25677626b35f762f68eef79c08677a363212d11f6'
            'dcda6a43eb3816e8af3e4175035891f86e131d5e0ace015182cbecc213f6232e'
            'e792e2f00d7774866e46f90327a0346bf61e92f4f8299a6be7d5d7d59172c36d')

prepare() {
  # Populate vendor.sh's cache from makepkg's pinned sources. Its own extraction
  # and patches can then run without downloading anything during prepare().
  local cache="$srcdir/vendor-cache/zhr-vendor"
  local entry repo archive
  mkdir -p "$cache"
  for archive in "${noextract[@]}"; do
    cp "$srcdir/$archive" "$cache/$archive"
  done
  for entry in \
    'lzhl:lzhl.zip' \
    'gamespy:gamespy.zip' \
    'SDL3:SDL3-3.4.16.zip' \
    'miniaudio:miniaudio-0.11.25.zip' \
    'glslang:glslang-vulkan-sdk-1.4.357.0.zip' \
    'SPIRV-Cross:SPIRV-Cross-1a616956.zip' \
    'SDL_shadercross:SDL_shadercross-1ff05bec.zip' \
    'freetype:freetype-2.14.3.zip'; do
    repo=${entry%%:*}
    archive=${entry#*:}
    git -C "$srcdir/$repo" archive --format=zip --prefix="$repo/" \
      --output="$cache/$archive" HEAD
  done
  TMPDIR="$srcdir/vendor-cache" "$srcdir/$pkgname/GeneralsMD/Code/Tools/vendor.sh" --no-art --force

  cd $pkgname
  patch -Np1 < ../mission-reset.patch
}

build() {
  cmake -S "$pkgname/GeneralsMD/Code" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_POLICY_VERSION_MINIMUM=3.5
  cmake --build build --target generals zh_overlay
}

package() {
  local REPO="$srcdir/$pkgname"
  local CODE="$REPO/GeneralsMD/Code"
  local BUILD="$srcdir/build"
  local size linked entries entry
  local -a libraries

  # The engine discovers ../share/generals-modernized/overlay from its executable.
  install -Dm755 "$BUILD/generals" "$pkgdir/usr/bin/$pkgname"
  install -d "$pkgdir/usr/share/$pkgname"
  cp -a "$BUILD/overlay" "$pkgdir/usr/share/$pkgname/"
  install -Dm644 "$srcdir/$pkgname.desktop" "$pkgdir/usr/share/applications/$pkgname.desktop"
  for size in 48 128; do
    install -d "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps"
    python "$CODE/Tools/generals-icon.py" png "$CODE/Main/Generals.ico" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/$pkgname.png" "$size"
  done

  # Use upstream's license table to cover every statically linked dependency.
  source "$CODE/Tools/package-common.sh"
  linked=$(package_link_libraries "$BUILD/build.ninja" "$BUILD/linked-libraries.txt")
  mapfile -t libraries <<< "$linked"
  entries=$(package_license_entries "$CODE/Tools/macos-app-licenses.txt" "${libraries[@]}")
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  for entry in $entries; do
    license_entry "$entry" "$pkgdir/usr/share/licenses/$pkgname"
  done
  install -m644 "$REPO/NOTICE.md" "$pkgdir/usr/share/licenses/$pkgname/"
  cp -a "$CODE/Libraries/Source/glslang/LICENSES" "$pkgdir/usr/share/licenses/$pkgname/glslang"
  cp -a "$CODE/Libraries/Source/SPIRV-Cross/LICENSES" "$pkgdir/usr/share/licenses/$pkgname/SPIRV-Cross"
}
