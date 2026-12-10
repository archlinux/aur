# Maintainer: Angelo Theodorou <encelo at gmail dot com>
# Contributor: Ferenc Boldog <ferenc.boldog at gmail dot com>

pkgname=winuae
pkgver=6.1.0
pkgrel=1
pkgdesc="Amiga emulator"
arch=('x86_64')
url="https://github.com/tonioni/WinUAE"
license=('GPL-2.0-or-later' 'GPL-2.0-only')
depends=('alsa-lib' 'dtc' 'ffmpeg' 'flac' 'freetype2' 'glib2' 'glibc' 'hicolor-icon-theme'
         'libgcc' 'libglvnd' 'libmpeg2' 'libpcap' 'libpng' 'libstdc++' 'lua'
         'qt6-base' 'sdl3' 'zlib')
makedepends=('cmake' 'git' 'ninja' 'python')
options=('!lto')

_tag=6100
_qemu_ver=11.1.4
# Revisions pinned by upstream's CMakeLists.txt
_builder_commit=33b95a6fd7a47a97cc885f917f51c53041e886cb
_floppybridge_commit=710fa15cb200303f8c4bde1c931786175f301a68

source=("git+$url.git#tag=$_tag"
        "git+https://github.com/reinauer/uae-ppc-plugin.git#commit=$_builder_commit"
        "git+https://github.com/RobSmithDev/FloppyDriveBridge.git#commit=$_floppybridge_commit"
        "https://download.qemu.org/qemu-$_qemu_ver.tar.xz"
        "https://www.7-zip.org/a/lzma1604.7z"
        "https://download.abime.net/winuae/stuff/drive_sounds.zip")
noextract=("qemu-$_qemu_ver.tar.xz" "lzma1604.7z" "drive_sounds.zip")
sha256sums=('8438560b51d4c19a3b2ac978d8630257c58daa44b610803a41705b2d0aa5a938'
            '0b576b3acdfb235adee40eb3887dd6f027ee1f44f9bdb1f86195889d71269453'
            'f4ce57b548f7777551b8b5952b65e3be0d6410d5237337c72f8842bb8118a1d9'
            '2ec793f6eb71425797906837e05f7539df2ba580810d5bcfcbb06f2dc9b07458'
            'edf8690e9d5ae0dbe80751e3df247bb4e1b497b100c4af5b95fc50a5c2e5b04f'
            '2efbe66d090c50f5b58e1248a1cab5c1886c7d203bd2f1d26d1ec382b3ffb088')

prepare() {
  mkdir -p drive-sounds
  bsdtar -xf drive_sounds.zip -C drive-sounds

  # Do not compile the build directory into the binary as a resource fallback
  sed -i 's|WINUAE_UNIX_SOURCE_DIR="${CMAKE_CURRENT_SOURCE_DIR}"|WINUAE_UNIX_SOURCE_DIR="${CMAKE_INSTALL_FULL_DATADIR}/winuae"|' \
    WinUAE/CMakeLists.txt

  # Upstream's Makefile ignores the compiler and linker flags
  sed -i 's/$(CXX) $(CPPFLAGS) -o/$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(LDFLAGS) -o/' \
    FloppyDriveBridge/Makefile
}

build() {
  # PPC emulation plugin: a patched QEMU, with autodetected features disabled
  QEMU_UAE_QEMU_VERSION=$_qemu_ver uae-ppc-plugin/build-qemu-uae-plugin.sh \
    --tarball "$srcdir/qemu-$_qemu_ver.tar.xz" \
    --work-dir "$srcdir/qemu-uae-build" \
    --output "$srcdir/qemu-uae.so" \
    -- --without-default-features --enable-fdt=system --disable-download

  cmake -S WinUAE -B build -G Ninja \
    -D CMAKE_BUILD_TYPE=None \
    -D CMAKE_INSTALL_PREFIX=/usr \
    -D WINUAE_QEMU_UAE_PLUGIN_FILE="$srcdir/qemu-uae.so" \
    -D WINUAE_FLOPPYBRIDGE_SOURCE_DIR="$srcdir/FloppyDriveBridge" \
    -D WINUAE_FLOPPYBRIDGE_FETCH=OFF \
    -D WINUAE_LZMA_SDK_DIR="$srcdir/lzma-sdk" \
    -D WINUAE_LZMA_SDK_URL="file://$srcdir/lzma1604.7z" \
    -D WINUAE_DRIVE_SOUNDS_DIR="$srcdir/drive-sounds" \
    -D WINUAE_DRIVE_SOUNDS_FETCH=OFF \
    -D WINUAE_LUA_FETCH=OFF
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
