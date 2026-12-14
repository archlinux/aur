# Maintainer: Paul Klein <paulddq@gmail.com>
pkgname=plasmashot
pkgver=0.8.0
pkgrel=1
pkgdesc='Capture and record windows, regions and displays on Plasma Wayland with HDR screenshot export'
arch=('x86_64')
url='https://github.com/0ekk/plasmashot'
# The package bundles OpenCV and libultrahdr (Apache-2.0), libheif (LGPL) and Material Symbols (Apache-2.0).
license=('GPL-3.0-only' 'Apache-2.0' 'LGPL-3.0-or-later')
# The result thumbnail launches xdg-open for files and as a file-manager fallback.
depends=('kwin' 'qt6-base' 'qt6-svg' 'layer-shell-qt' 'kcoreaddons' 'glib2' 'xdg-utils'
         'libepoxy' 'wayland' 'libdrm' 'mesa' 'libglvnd' 'glibc' 'libgcc' 'libstdc++'
         'icu' 'openssl' 'libjpeg-turbo' 'x265' 'libde265' 'aom' 'openh264' 'ffmpeg' 'libpulse')
makedepends=('cmake' 'extra-cmake-modules' 'nlohmann-json' 'vulkan-headers' 'wayland-protocols')
checkdepends=('desktop-file-utils')
optdepends=('qt6-translations: localized standard Qt dialogs'
            'tesseract: local text recognition in the editor'
            'tesseract-data-eng: English text recognition'
            'tesseract-data-chi_sim: simplified Chinese text recognition'
            'curl: optional PaddleOCR HTTP backend')
# With GCC LTO, unused GPU libraries survive --as-needed in the editor ELF.
options=('!lto')
_uhdr=e5f5a022fe96fc4dc2ee35c19f733a50df807abe
_heif=4a3f74bc593ebfc29becc1ed5dd0a61cc66d40e1
_opencv=5.1.0
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "libultrahdr-$_uhdr.tar.gz::https://codeload.github.com/google/libultrahdr/tar.gz/$_uhdr"
        "libheif-$_heif.tar.gz::https://codeload.github.com/strukturag/libheif/tar.gz/$_heif"
        "opencv-$_opencv.tar.gz::https://codeload.github.com/opencv/opencv/tar.gz/refs/tags/$_opencv")
noextract=("libheif-$_heif.tar.gz")
sha256sums=('a224d9b71310832961ec089166300f6f823e9f54b730548929de77b8e59dfb9e'
            '5a7b6347a4a32c6936b81392cd6394250649380202f86c8214042aa645cc385c'
            'b497316d557b8a5683066b446dc0df500a6d19da36ecf03753f40f22ac4c05d3'
            '638c1dae7e37e45afea21aa217dc667ad7cf57acc66cdf652c074f1e0e5ad6d2')

prepare() {
    patch -d "libultrahdr-$_uhdr" -p1 --batch --forward -i "$srcdir/plasmashot-$pkgver/cmake/ultrahdr-heic.patch"
}

build() {
    export CFLAGS="$CFLAGS -ffile-prefix-map=$srcdir=/usr/src/debug/$pkgname"
    export CXXFLAGS="$CXXFLAGS -ffile-prefix-map=$srcdir=/usr/src/debug/$pkgname"
    cmake -S "plasmashot-$pkgver" -B build \
        -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_INSTALL_LIBDIR=lib \
        -DBUILD_TESTING=OFF -DPLASMASHOT_BUILD_HYPRLAND=OFF -DPLASMASHOT_BUILD_PLASMA=ON \
        -DPLASMASHOT_GAINMAP_HEIC=ON -DFETCHCONTENT_FULLY_DISCONNECTED=ON \
        -DFETCHCONTENT_SOURCE_DIR_PLASMASHOT_OPENCV="$srcdir/opencv-$_opencv" \
        -DFETCHCONTENT_SOURCE_DIR_ULTRAHDR="$srcdir/libultrahdr-$_uhdr" \
        -DPLASMASHOT_LIBHEIF_URL="$srcdir/libheif-$_heif.tar.gz"
    cmake --build build
}

check() {
    DESTDIR="$srcdir/check" cmake --install build --component plasma
    test -x "$srcdir/check/usr/bin/plasmashot"
    cmp "$srcdir/opencv-$_opencv/LICENSE" "$srcdir/check/usr/share/licenses/$pkgname/opencv-LICENSE"
    test -f "$srcdir/check/usr/lib/qt6/plugins/kwin/effects/plugins/plasmashot_effect.so"
    desktop-file-validate "$srcdir/check/usr/share/applications/org.plasmashot.Plasma.desktop"
}

package() {
    DESTDIR="$pkgdir" cmake --install build --component plasma
    # Keep KDE's plugin ID stable but give QPluginLoader a new canonical path on upgrade.
    local plugin="$pkgdir/usr/lib/qt6/plugins/kwin/effects/plugins/plasmashot_effect.so"
    local release="$pkgdir/usr/lib/$pkgname/$pkgver-$pkgrel"
    install -d "$release"
    mv "$plugin" "$release/"
    ln -sr "$release/${plugin##*/}" "$plugin"
}
