# Maintainer: Seraphim Pardee <me at srp dot life>
pkgname=rlshim
pkgver=1.6.0
pkgrel=2
pkgdesc="A lightweight, native Linux launcher for RuneLite."
arch=('x86_64' 'aarch64')
url="https://github.com/RdrSeraphim/rlshim"
license=('BSD-2-Clause')
depends=(
    'glib2'
    'glibc'
    'java-runtime>=11'
    'libgcc'
    'libglvnd'
    'libsecret'
    'libstdc++'
    'libx11'
    'libxcb'
    'libxkbcommon'
    'libxkbcommon-x11'
    'wayland'
)
makedepends=('cargo' 'curl')
optdepends=(
    'org.freedesktop.secrets: store Jagex credentials in system keyring'
    'xdg-utils: open Jagex login URLs in browser'
)
provides=('rlshim')
conflicts=('rlshim')
source=("$pkgname-$pkgver.tar.gz::https://github.com/RdrSeraphim/rlshim/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('53396f9ae845c2051074280fc401d3cf520c334410f59b97835eac58355594e7')

build() {
    cd "$pkgname-$pkgver"
    cargo build --release --locked
}

package() {
    cd "$pkgname-$pkgver"
    DESTDIR="$pkgdir" PREFIX=/usr make install
}
