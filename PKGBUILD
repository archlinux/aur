# Maintainer: Martin Vacek <martin3225.dev at gmail dot com>

pkgname=puls
pkgver=1.0.0
pkgrel=1
pkgdesc="Calm music player with crossfade, visualisations, listening statistics and phone sync"
arch=('x86_64')
url="https://github.com/Martin3225/Puls"
license=('MIT')
depends=(
    'ffmpeg'
    'glibc'
    'hicolor-icon-theme'
    'kdbusaddons'
    'kwayland'
    'kwindowsystem'
    'libgcc'
    'libpipewire'
    'libstdc++'
    'mpvqt'
    'pipewire'
    'qt6-base'
    'qt6-declarative'
    'qt6-svg'
    'sqlite'
    'taglib'
)
makedepends=(
    'cmake'
    'git'
    'ninja'
    'qt6-shadertools'
    'qt6-tools'
)
checkdepends=('rsync')
optdepends=(
    'deno: downloads and videos from YouTube'
    'kdeconnect: synchronisation with a phone'
    'qt6-imageformats: covers in WebP'
    'rsync: synchronisation with a phone'
    'yt-dlp: downloads and videos from YouTube'
)
source=("git+$url.git#tag=v$pkgver")
b2sums=('1c4443d91f26c0d8af429dbb563a77d336ff434da1cfb110d273ef0de0cce974bfc8005c6ad14c29258bbd03857a915b343a69bf7aec77297fc3f362bb2f78bc')

build() {
    cmake -S Puls -B build -G Ninja -Wno-dev \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_SKIP_INSTALL_RPATH=ON
    cmake --build build
}

check() {
    QT_QPA_PLATFORM=offscreen ctest --test-dir build --output-on-failure
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
        Puls/LICENSE Puls/docs/third-party.md
}
