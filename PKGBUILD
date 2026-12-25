# Maintainer: gimgiwer <gimgiwer@gmail.com>
# Set SWIFTIFY_LOCAL_VIDEO=ON to enable local video playback via Qt Multimedia.
_local_video="${SWIFTIFY_LOCAL_VIDEO:-OFF}"
pkgname=swiftify-git
pkgver=0.27.0.r0.gbf9fffb
pkgrel=1
pkgdesc="A Spotify player for Wayland, in Material 3 after end4 (git master)"
arch=('x86_64' 'aarch64')
url="https://github.com/swiftify-org/swiftify"
license=('GPL-3.0-or-later')
depends=(
    'alsa-lib'
    'hicolor-icon-theme'
    'libpulse'
    'openssl'
    'qcoro'
    'qt6-base'
    'qt6-declarative'
    'qt6-wayland'
    'qt6-websockets'
    'qtkeychain-qt6'
)
if [[ "$_local_video" == "ON" || "$_local_video" == "1" ]]; then
    depends+=('qt6-multimedia')
fi
makedepends=(
    'cmake'
    'git'
    'ninja'
    'qt6-shadertools'
    'rust'
)
optdepends=(
    'ttf-material-symbols-variable-git: icon font, if not bundled'
    'xdg-desktop-portal: native file picker for cover photos'
)
provides=('swiftify')
conflicts=('swiftify')
options=('!lto')
source=("${pkgname}::git+https://github.com/swiftify-org/swiftify.git")
sha256sums=('SKIP')

pkgver() {
    cd "${pkgname}"
    git describe --long --tags --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
    cmake -B build -S "${pkgname}" -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DBUILD_TESTING=OFF \
        -DSWIFTIFY_LOCAL_VIDEO="$_local_video"
    cmake --build build
}

package() {
    DESTDIR="${pkgdir}" cmake --install build
}
