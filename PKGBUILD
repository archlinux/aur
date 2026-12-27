# Maintainer: Martin Vacek <martin3225.dev at gmail dot com>

pkgname=puls-player-bin
pkgver=1.1.0
pkgrel=1
pkgdesc="Calm music player with crossfade, visualisations, listening statistics and phone sync (already built)"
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
optdepends=(
    'deno: downloads and videos from YouTube'
    'kdeconnect: synchronisation with a phone'
    'qt6-imageformats: covers in WebP'
    'rsync: synchronisation with a phone'
    'yt-dlp: downloads and videos from YouTube'
)
provides=("puls=$pkgver")
conflicts=('puls')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/puls-$pkgver-arch-x86_64.tar.zst")
b2sums=('8b1497c7776ca8fffcae8e1f485be25040f9b41dbdc6132023d7c0b72ac63e6183587c419f361a61c0ba22df6a87bad91c122d92a799dfe07cf6d00aa9adb25d')

package() {
    cp -r --preserve=mode,timestamps usr "$pkgdir/"
}
