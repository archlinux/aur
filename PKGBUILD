# Maintainer: Liviu Nicoara <lnicoara at thinkoid dot org>

pkgname=ypdf-git
pkgver=0.1.0.r5.g7123ad5
pkgrel=1
pkgdesc="PDF parser/model library, headless Cairo renderer, and vim-style SDL2 viewer"
arch=('x86_64' 'aarch64')
url="https://github.com/thinkoid/ypdf"
license=('WTFPL')
depends=('boost-libs' 'zlib' 'libjpeg-turbo' 'jbig2dec' 'openjpeg2' 'libccittfax'
         'cairo' 'freetype2' 'fontconfig' 'sdl2')
makedepends=('git' 'meson' 'boost')
optdepends=('boost: headers for developing against libypdf')
provides=('ypdf')
conflicts=('ypdf')
# libypdf installs a static archive (.a); keep it intact and avoid slim-LTO
# bytecode that non-LTO consumers cannot link.
options=('staticlibs' '!lto')
source=("ypdf::git+https://github.com/thinkoid/ypdf.git")
sha256sums=('SKIP')

pkgver() {
    cd ypdf
    git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
    arch-meson ypdf build -Dviewer=enabled
    meson compile -C build
}

check() {
    meson test -C build --print-errorlogs
}

package() {
    meson install -C build --destdir "$pkgdir" --skip-subprojects
    install -Dm644 ypdf/LICENSE \
            "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
