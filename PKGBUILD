# Maintainer: Seraphim Pardee <me at srp dot life>
pkgname=rlshim-git
pkgver=1.6.0.r0.gb89e708
pkgrel=2
pkgdesc="A lightweight, native Linux launcher for RuneLite. (Git version)"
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
makedepends=('cargo' 'curl' 'git')
optdepends=(
    'org.freedesktop.secrets: store Jagex credentials in system keyring'
    'xdg-utils: open Jagex login URLs in browser'
)
provides=('rlshim')
conflicts=('rlshim')
source=("git+https://github.com/RdrSeraphim/rlshim.git")
sha256sums=('SKIP')

pkgver() {
  cd rlshim
  git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
    cd rlshim
    cargo build --release --locked
}

package() {
    cd rlshim
    DESTDIR="$pkgdir" PREFIX=/usr make install
}
