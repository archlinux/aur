# Maintainer: Blaadick <null>

pkgname="libraven"
pkgdesc="Lightweight multithreaded GUI library in C for editors and tools"
url="https://github.com/oscar-soirey/Raven"
license=("Apache-2.0" "OFL-1.1" "MIT OR Unlicense" "Zlib" "MIT")
pkgver="0.3.1"
pkgrel=1
arch=("x86_64")
depends=(
    "glibc"
    "libx11"
    "vulkan-icd-loader"
)
optdepends=(
    "wayland: native Wayland windows"
    "libxkbcommon: native Wayland windows"
    "libdecor: window decorations on Wayland compositors without server-side ones"
    "libxi: touch and pen input on X11"
    "zenity: system file dialogs"
    "kdialog: system file dialogs"
    "dbus: accessibility through AT-SPI, notifications and tray"
    "curl: remote images in Markdown"
    "chromium: web pages (raven_web)"
    "python: Python bindings"
    "enchant: system spell checking"
    "gst-plugins-base: audio and video playback"
)
makedepends=(
    "cmake"
    "ninja"
    "vulkan-headers"
)
checkdepends=(
    "python"
    "wayland"
    "libxkbcommon"
)
source=(
    "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
    "media-error-event.patch"
)
b2sums=(
    "1e3259634a636f0fa9fb85c325c8c7b6c2bd8305e18b41fa7629f3dcad81a2d9d6be372dfdde4b93f5e33e8efaf6e31d308be96cbd181ad1fb2e1a9be2d7515d"
    "64535ec78d6cedefba71ba40fe52365f5d99e59ce93792a46d61d8e0aadb04a5ff6873910db5f245916ddbade98df55ff1a98fee71a6c44732e27100c34e6421"
)

prepare() {
    cd "Raven-$pkgver"
    patch -Np1 -i "$srcdir/media-error-event.patch"
}

build() {
    CFLAGS+=" -DNDEBUG"
    cmake -B build -S "Raven-$pkgver" -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DRAVEN_BUILD_SHARED=ON \
        -DRAVEN_BUILD_TOOLS=ON \
        -DRAVEN_BUILD_TESTS=ON \
        -DRAVEN_BUILD_EXAMPLES=OFF \
        -DRAVEN_WAYLAND=ON \
        -DRAVEN_FETCH_VULKAN_HEADERS=OFF \
        -Wno-dev
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    cd "Raven-$pkgver"

    local licenses="$pkgdir/usr/share/licenses/$pkgname"
    install -Dm644 LICENSE NOTICE -t "$licenses"
    install -Dm644 third_party/wayland-protocols/COPYING -t "$pkgdir/usr/share/raven/licenses/wayland-protocols"
    install -Dm644 tools/designer/fonts/OFL-*.txt -t "$pkgdir/usr/share/raven/licenses/designer-fonts"
    ln -s /usr/share/raven/licenses "$licenses/third_party"
}
