# Based on Arch Linux kpipewire 6.8.4-1 (Antonio Rojas).
pkgname=kpipewire-nvenc
pkgver=6.8.4
pkgrel=4
pkgdesc="KPipeWire with automatic NVIDIA H.264 NVENC, GPU color conversion and fractional frame pacing"
arch=(x86_64)
url="https://invent.kde.org/plasma/kpipewire"
license=(LGPL-2.0-or-later)
depends=(ffmpeg glibc kcoreaddons ki18n libdrm libepoxy libpipewire
         libstdc++ libva mesa qt6-base qt6-declarative)
optdepends=('nvidia-utils: NVIDIA NVENC runtime')
makedepends=(cmake extra-cmake-modules ffnvcodec-headers)
provides=("kpipewire=$pkgver-$pkgrel")
conflicts=(kpipewire)
source=("https://download.kde.org/stable/plasma/$pkgver/kpipewire-$pkgver.tar.xz"
        nvenc.patch)
sha256sums=('46ac2f7ddb4e2b4ea7580174cc52341b0702904a4e40edfc6e3aad5d859f52ce'
            '95e37c4c7448183b7952d72fff85727ce211849f1fd3874f45d7042aac040f1a')

prepare() {
    cd "kpipewire-$pkgver"
    patch --batch --forward --fuzz=0 -p1 -i "$srcdir/nvenc.patch"
}

build() {
    cmake -B build -S "kpipewire-$pkgver" \
        -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=Release -DBUILD_TESTING=OFF
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    grep -aqF 'h264_nvenc' "$pkgdir/usr/lib/libKPipeWireRecord.so.6"
}
