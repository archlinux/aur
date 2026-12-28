# Maintainer: Skiftsu <skiftsuemail at proton dot me>
pkgname=waoden-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Desktop GUI client for managing Linux packages"
arch=('x86_64')
url="https://github.com/Skiftsu/waoden"
license=('GPL-3.0-or-later')
depends=(
    'cmark-gfm'
    'fontconfig'
    'glib2'
    'libarchive'
    'libgcc'
    'libqtxdg'
    'libstdc++'
    'man'
    'nvtop>=3.3.2'
    'qcoro'
    'qt6-base>=6.12'
    'qt6-declarative'
    'qt6-svg'
    'resvg'
    'syntax-highlighting'
    'yaml-cpp'
    'zlib'
)
provides=("waoden")
conflicts=('waoden')
options=('!strip' '!debug')
source=(
    "waoden-$pkgver::$url/releases/download/v$pkgver/waoden"
    'waoden.desktop'
    'icon.svg'
)
sha256sums=(
    '42411758159d27db0cc06f67945378aa63cf33c02b25af30d80b39c2948d55c2'
    '84d8626592c2fe2986ac644727a2eb13b4172d939da8a80e8f742d64b0a518c9'
    'ae18534f2918da63f8ec1048c30e13b159e736f888246595f4dbbb947d647caf'
)

package() {
    install -Dm755 "$srcdir/waoden-$pkgver" "$pkgdir/usr/bin/waoden"
    install -Dm644 "$srcdir/waoden.desktop" "$pkgdir/usr/share/applications/waoden.desktop"
    install -Dm644 "$srcdir/icon.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/waoden.svg"
}
